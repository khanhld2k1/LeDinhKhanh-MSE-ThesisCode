// Import the functions you need from the SDKs you need
import { initializeApp } from "firebase/app";
import { getDatabase, ref, onValue } from "firebase/database";
// TODO: Add SDKs for Firebase products that you want to use
// https://firebase.google.com/docs/web/setup#available-libraries

// Your web app's Firebase configuration
// For Firebase JS SDK v7.20.0 and later, measurementId is optional
const firebaseConfig = {
  apiKey: "AIzaSyCz0VB6NY9fczjKi9ShUF7mZviv_B4PeSw",
  authDomain: "gaming-chat-database.firebaseapp.com",
  projectId: "gaming-chat-database",
  storageBucket: "gaming-chat-database.firebasestorage.app",
  messagingSenderId: "663765441754",
  appId: "1:663765441754:web:d4fce1e36105c46f24d9e3",
  measurementId: "G-FK20TP5GGM"
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);
const db = getDatabase(app);
export { db, ref, onValue };