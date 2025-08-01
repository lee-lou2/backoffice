// Firebase 설정 파일
const FIREBASE_CONFIG = {
    apiKey: "",
    authDomain: "",
    projectId: "",
    storageBucket: "",
    messagingSenderId: "",
    appId: "",
    measurementId: ""
};

const VAPID_KEY = '';

// 서비스 워커에서도 접근 가능하도록 전역 스코프에 설정
if (typeof self !== 'undefined') {
    // 서비스 워커 환경
    self.FIREBASE_CONFIG = FIREBASE_CONFIG;
    self.VAPID_KEY = VAPID_KEY;
} else if (typeof window !== 'undefined') {
    // 메인 스레드 환경
    window.FIREBASE_CONFIG = FIREBASE_CONFIG;
    window.VAPID_KEY = VAPID_KEY;
}
