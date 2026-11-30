import { initializeApp } from 'firebase/app'
import { getAuth } from 'firebase/auth'
import { getFirestore } from 'firebase/firestore'
import { getStorage } from 'firebase/storage'

const firebaseConfig = {
  apiKey: import.meta.env.VITE_FIREBASE_API_KEY || 'AIzaSyAPMcJZU-hJPX28hADXf25Jr3C-hhnWJWw',
  authDomain: import.meta.env.VITE_FIREBASE_AUTH_DOMAIN || 'baladi-restaurant-4ed4a.firebaseapp.com',
  projectId: import.meta.env.VITE_FIREBASE_PROJECT_ID || 'baladi-restaurant-4ed4a',
  storageBucket: import.meta.env.VITE_FIREBASE_STORAGE_BUCKET || 'baladi-restaurant-4ed4a.firebasestorage.app',
  messagingSenderId: import.meta.env.VITE_FIREBASE_MESSAGING_SENDER_ID || '926023628656',
  appId: import.meta.env.VITE_FIREBASE_APP_ID || '1:926023628656:web:e3b8f5d22666dd0d6841b5',
}

const app = initializeApp(firebaseConfig)

export const auth = getAuth(app)
export const db = getFirestore(app)
export const storage = getStorage(app)

export const PUBLIC_SITE_URL =
  import.meta.env.VITE_PUBLIC_SITE_URL ||
  'https://baladi-site.onrender.com'
