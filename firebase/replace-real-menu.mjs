/**
 * Replace demo Firestore menu with the real Baladi Baladi menu.
 * Usage (from repo root):
 *   node firebase/replace-real-menu.mjs
 */
import { readFileSync, copyFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { initializeApp } from 'firebase/app'
import { getAuth, signInWithEmailAndPassword } from 'firebase/auth'
import {
  getFirestore,
  collection,
  getDocs,
  doc,
  writeBatch,
  setDoc,
} from 'firebase/firestore'

const here = dirname(fileURLToPath(import.meta.url))
const seedPath = join(here, 'real_menu_seed.json')
const seed = JSON.parse(readFileSync(seedPath, 'utf8'))

// Keep seed.json in sync for future seeds
copyFileSync(seedPath, join(here, 'seed.json'))

const app = initializeApp({
  apiKey: process.env.VITE_FIREBASE_API_KEY || 'AIzaSyAPMcJZU-hJPX28hADXf25Jr3C-hhnWJWw',
  authDomain: process.env.VITE_FIREBASE_AUTH_DOMAIN || 'baladi-restaurant-4ed4a.firebaseapp.com',
  projectId: process.env.VITE_FIREBASE_PROJECT_ID || 'baladi-restaurant-4ed4a',
  storageBucket: process.env.VITE_FIREBASE_STORAGE_BUCKET || 'baladi-restaurant-4ed4a.firebasestorage.app',
  messagingSenderId: process.env.VITE_FIREBASE_MESSAGING_SENDER_ID || '926023628656',
  appId: process.env.VITE_FIREBASE_APP_ID || '1:926023628656:web:e3b8f5d22666dd0d6841b5',
})

const auth = getAuth(app)
const db = getFirestore(app)

const email = process.env.BALADI_ADMIN_EMAIL || 'admin@baladi-restaurant.app'
const password = process.env.BALADI_ADMIN_PASSWORD || 'Bb!xZO8#BnWh@*id0'

await signInWithEmailAndPassword(auth, email, password)
console.log('Signed in as', email)

async function clearCollection(name) {
  const snap = await getDocs(collection(db, name))
  const docs = snap.docs
  for (let i = 0; i < docs.length; i += 400) {
    const chunk = docs.slice(i, i + 400)
    const batch = writeBatch(db)
    for (const d of chunk) batch.delete(d.ref)
    await batch.commit()
    console.log(`Deleted ${chunk.length} docs from ${name}`)
  }
}

async function writeCollection(name, docs) {
  const entries = Object.entries(docs || {})
  for (let i = 0; i < entries.length; i += 400) {
    const chunk = entries.slice(i, i + 400)
    const batch = writeBatch(db)
    for (const [id, data] of chunk) {
      batch.set(doc(db, name, id), data)
    }
    await batch.commit()
    console.log(`Wrote ${chunk.length} docs to ${name}`)
  }
}

await clearCollection('categories')
await clearCollection('menu_items')
await clearCollection('advertisements')

await setDoc(doc(db, 'site_settings', 'main'), seed.site_settings.main, { merge: true })
console.log('Updated site_settings/main')

await writeCollection('categories', seed.categories)
await writeCollection('menu_items', seed.menu_items)
await writeCollection('advertisements', seed.advertisements)

console.log('Real menu replace complete.')
process.exit(0)
