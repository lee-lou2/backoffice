// Firebase config 파일 import
importScripts('/static/js/firebase-config.js');

// Firebase 초기화
firebase.initializeApp(self.FIREBASE_CONFIG);

const messaging = firebase.messaging();

// 백그라운드에서 메시지 처리
messaging.onBackgroundMessage((payload) => {
  console.log('[firebase-messaging-sw.js] Received background message ', payload);
  // Customize notification here
  const notificationTitle = payload.notification.title;
  const notificationOptions = {
    body: payload.notification.body,
    icon: '/static/favicon.ico',
    badge: '/static/favicon.ico',
    tag: 'notification-' + Date.now(),
    requireInteraction: false
  };

  self.registration.showNotification(notificationTitle, notificationOptions);
});