// Firebase config 파일을 먼저 로드
const script = document.createElement('script');
script.src = '/static/js/firebase-config.js';
script.onload = function() {
    // config 로드 완료 후 Firebase 초기화
    firebase.initializeApp(window.FIREBASE_CONFIG);

    navigator.serviceWorker.register('/static/firebase-messaging-sw.js')
    .then((registration) => {
        console.log('Service Worker registered:', registration);
        const messaging = firebase.messaging();
        messaging.useServiceWorker(registration);
        return navigator.serviceWorker.ready;
    })
    .then(() => {
        console.log('Service Worker is ready');
        initializeMessaging();
    })
    .catch((error) => {
        console.error('Service Worker registration failed:', error);
    });
};
document.head.appendChild(script);

function initializeMessaging() {
    const messaging = firebase.messaging();
    
    function requestPermission() {
        console.log('Requesting permission...');
        Notification.requestPermission().then((permission) => {
            if (permission === 'granted') {
                console.log('Notification permission granted.');
                messaging.getToken({ vapidKey: window.VAPID_KEY })
                .then((currentToken) => {
                    if (currentToken) {
                        console.log('FCM Token:', currentToken);
                        sendTokenToServer(currentToken);
                    } else {
                        console.log('No registration token available. Request permission to generate one.');
                    }
                }).catch((err) => {
                    console.log('An error occurred while retrieving token. ', err);
                });
            } else {
                console.log('Unable to get permission to notify.');
            }
        });
    }
    
    requestPermission();
    
    messaging.onTokenRefresh(() => {
        messaging.getToken({ vapidKey: window.VAPID_KEY }).then((refreshedToken) => {
            console.log('Token refreshed.');
            sendTokenToServer(refreshedToken);
        }).catch((err) => {
            console.log('Unable to retrieve refreshed token ', err);
        });
    });

    // 포그라운드에서 메시지 처리
    messaging.onMessage((payload) => {
        console.log('Message received in foreground: ', payload);

        // 포그라운드에서도 알림 표시
        if (Notification.permission === 'granted') {
            const notificationTitle = payload.notification.title;
            const notificationOptions = {
                body: payload.notification.body,
                icon: '/static/favicon.ico',
                badge: '/static/favicon.ico',
                tag: 'notification-' + Date.now(),
                requireInteraction: false
            };

            new Notification(notificationTitle, notificationOptions);
        }
    });
}

function getCsrfToken() {
    const getCookie = (name) => {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }
    return getCookie('csrftoken');
}

function sendTokenToServer(token) {
    const csrftoken = getCsrfToken();

    fetch('/v1/notification/token/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': csrftoken,
        },
        body: JSON.stringify({
            token: token
        }),
    })
    .then(response => {
        if (response.ok) {
            return response.json();
        }
        throw new Error('Token registration failed');
    })
    .then(data => {
        console.log('FCM token sent successfully:', data);
    })
    .catch((error) => {
        console.error('Error sending FCM token:', error);
    });
}