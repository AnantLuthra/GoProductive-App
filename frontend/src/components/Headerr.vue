<script setup>
import { defineProps, ref } from 'vue';
import { useRouter } from 'vue-router';
import axios from 'axios';
import API_BASE_URL from '@/config/api';

const router = useRouter();

const props = defineProps({
    title: {
        type: String,
        default: "GoProductive"
    },
    options: {
        type: Object,
        default: () => ({
            "Home": "#home",
            "About": "#about",
            "Contact Us": "#contact-us",
            "Login": "#login-slot"
        })
    },
})


const logout = () => {
    localStorage.clear();
    router.push("/");
}

</script>


<template>
    <header>
        <nav>
            <div class="l1">
                <div class="all-center" id="logo">
                    <a id="app-name" href="/" style="text-decoration: none; color: white;">
                        <p v-if="title != ''">GoProductive | {{title}}</p>
                        <p v-else>GoProductive</p>
                    </a>
                </div>
                <ul v-if="title == ''">
                    <li><a href="#home">Home</a></li>
                    <li><a href="#about">About</a></li>
                    <li><a href="#contact-us">Contact Us</a></li>
                    <li><a href="#login-slot">Login</a></li>
                </ul>
                <ul v-else>
                    <li><a id="last-button" @click="logout">Logout</a></li>
                </ul>
            </div>
        </nav>
    </header>

</template>


<style scoped>
@import '@/assets/main.css';

@import url('https://fonts.googleapis.com/css2?family=Heebo:wght@300&family=Salsa&display=swap');

:root {
    --bg-color1: rgb(1, 137, 1);
}

* {
    margin: 0;
    padding: 0;
}

body {
    min-width: 210px;
}

header {
    background-color: var(--bg-color1);
}

nav {
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.l1 {
    display: flex;
    justify-content: center;
    align-items: center;
}

#logo {
    font-size: 38px;
    color: white;
    font-family: 'Salsa', cursive;
    padding: 12px 28px;
    padding-right: 100px;
}

#logo a p:hover {
    color: rgb(207, 207, 207);
}

nav ul {
    height: 9vh;
    display: flex;
    justify-content: start;
    align-items: center;
}

nav ul li {
    list-style: none;
    margin: 0 15px;
}

nav ul li a:hover {
    color: rgb(207, 207, 207);
}

nav ul li a {
    color: white;
    text-decoration: none;
    font-size: 24px;
    padding: 2px;
    font-family: 'Salsa', cursive;
}

#last-button{
    position: absolute;
    right: 60px;
    top: 20px;
}

#last-button:hover {
    cursor: pointer;
}
</style>