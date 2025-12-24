<script setup>
import { ref } from 'vue';

// Images imports
import aboutUs from '@/assets/images/features.png'
import upcomingQuiz from '@/assets/images/signup.png'
import OneImg from '@/assets/images/go_productive_landing.png'
import Headerr from '@/components/Headerr.vue';
import FooterH from '@/components/Footer-h.vue';

const homeImageUrl = ref(OneImg);
const aboutImageUrl = ref(aboutUs);
const upcomingQuizzesImageUrl = ref(upcomingQuiz);
</script>

<template>
    <div class="landing-page">
        <Headerr title=""/>
        <main>
            <section id="home">
                <div class="thumbnail">
                    <div class="heading">
                        Your all-in-one workspace to plan, track, and achieve more—every day
                    </div>
                    <div class="image-container sample-img">
                        <img :src="homeImageUrl" alt="Home Image" class="cropped-image">
                    </div>
                    <div class="back1"></div>
                    <div class="back2"></div>
                </div>
            </section>
            <div class="bar"></div>
            <div id="about" class="fast-service">
                <div class="dialog">Unlock Your Productivity: Organize Your Life with GoProductive!</div>
                <div id="sub-dialog">
                </div>
                <div id="info-4-quizmaster">
                    <h2>Features of GoProductive</h2>
                    <ul>
                        <li>Manage your daily tasks with due dates, priorities, and status tracking.</li>
                        <li>Get a clean, centralized dashboard to view today’s tasks and upcoming deadlines.</li>
                        <li>Create and store personal notes to capture ideas and important information.</li>
                        <li>Track your habits and build consistency with daily check-ins..</li>
                        <li>Monitor your productivity progress through simple insights and summaries.</li>
                        <li>Access quizzes anytime, anywhere from any device.</li>
                    </ul>
                </div>
                <div class="pic1">
                    <img :src="aboutImageUrl" alt="QuizPic">
                </div>
                <div class="line"></div>
            </div>
            <div class="testimonials">
                <h1>Testimonials from our users</h1>
                <div class="box">
                    <div class="review">
                        <img src="https://www.github.com/AnantLuthra.png" alt="profileimg">
                        <h4>Anant Luthra</h4>
                        <div class="comment">
                            <p>"GoProductive has completely transformed the way I organize my day. The clean interface and thoughtfully designed features make managing tasks and notes effortless. From quick task creation to a clear overview of daily priorities, everything feels seamless and intuitive. Having all my productivity tools in one place has helped me stay focused and consistent. Kudos to GoProductive for delivering a practical and well-crafted productivity experience!"</p>
                        </div>
                    </div>
                </div>
            </div>
            <section id="login-slot" class="testimonials">
                <div id="login-section">
                    <h1 style="font-size: 40px; background-color: lightgrey; margin-top: -50px; padding-bottom: 20px;">
                        Join GoProductive today and take control of your time and goals!
                        <br>
                        Sign up now to track your tasks, build better habits, and boost your productivity!
                    </h1>
                    <div
                        style="font-size: 50px; text-align: center; text-decoration: none; color: aqua; margin-top: 100px; display: flex; gap: 200px;">
                        <div>
                            <router-link class="enter-link" to="/login">Login</router-link>
                            <p style="color: green;">or</p>
                            <router-link class="enter-link" to="/signup">SignUp</router-link>
                        </div>
                        <div>
                            <img style="width: 400px;" :src="upcomingQuizzesImageUrl" alt="Login-side-img">
                        </div>
                    </div>
                </div>
            </section>
        </main>
        <FooterH/>
    </div>
</template>

<style scoped>
body {
    min-width: 210px;
}

main {
    min-height: calc(100vh - 9vh - 8vh);
    font-family: 'Salsa', cursive;
}

.image-container {
    overflow: hidden;
    width: calc(100% - 500px);
}

.cropped-image {
    width: 80%;
    height: 80%;
    height: auto;
    object-fit: cover;
}

.thumbnail {
    max-width: 100vw;
    min-height: calc(100vh - 9vh - 8vh);
    display: flex;
    align-items: center;
    justify-content: space-around;
    position: relative;
    overflow: hidden;
    min-height: 590px;
}

.heading {
    font-family: 'Salsa', cursive;
    font-size: 60px;
    align-content: left;
    width: 50%;
    padding: 10px 50px;
    text-align: left;
}

@keyframes video-hover {
    from {
        width: 95%;
    }

    to {
        width: 96%;
    }
}

.sample-vid {
    position: relative;
    text-align: center;
}

.sample-img img {
    width: 95%;
}

.sample-img img:hover {
    animation: video-hover 1s infinite alternate-reverse;
}

@keyframes back-move1 {
    from {
        transform: rotate(45deg) translate(10px, 0);
    }

    to {
        transform: rotate(45deg) translate(100px, 0);
    }
}

@keyframes back-move2 {
    from {
        transform: rotate(45deg) translate(800px, 0);
    }

    to {
        transform: rotate(45deg) translate(1000px, 0);
    }
}

.back1 {
    position: absolute;
    background-color: rgb(228, 254, 225);
    height: 200vw;
    width: 50vh;
    z-index: -2;
    transform: rotateZ(45deg) translate(10px, 0);
    box-shadow: 12px 17px 424px -5px rgb(215, 255, 215);
    animation: back-move1 6s infinite alternate-reverse linear;
}

.back2 {
    position: absolute;
    background-color: rgb(228, 254, 225);
    height: 200vw;
    width: 50vh;
    z-index: -2;
    transform: rotateZ(45deg) translate(800px, 0);
    box-shadow: 12px 17px 424px -5px rgb(215, 255, 215);
    animation: back-move2 6s infinite alternate-reverse linear;
}

.bar {
    width: 100%;
    height: 9vh;
    background-color: var(--bg-color3);
}


.fast-service {
    width: 100%;
    height: 105vh;
    position: relative;
    overflow: hidden;
    display: flex;
    justify-content: space-around;
    align-items: center;
    flex-direction: column;
    min-height: 800px;
}

.dialog {
    width: 70%;
    font-family: 'Salsa', cursive;
    font-size: 60px;
    align-content: center;
    text-align: center;
    padding: 0px 20px;
    padding-top: 7vh;
}

#info-4-quizmaster {
    width: 70vw;
    height: 350px;
    margin-left: -100px;
    margin-top: 60px;
    margin-bottom: -200px;
    padding: 20px;
    background-color: rgba(255, 255, 255, 0.5);
    backdrop-filter: blur(10px);
    border-radius: 8px;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

#info-4-quizmaster:hover {
    background-color: rgba(243, 243, 243, 0.5);
    backdrop-filter: blur(15px);
}

#info-4-quizmaster h2 {
    padding-left: 40px;
    margin-bottom: 38px;
    font-size: 30px;
    color: #333;
}

#info-4-quizmaster ul {
    list-style-type: disc;
    padding-left: 40px;
}

#info-4-quizmaster ul li {
    margin-bottom: 10px;
    font-size: 18px;
    color: #555;
}

.line {
    width: 20vw;
    height: 1000vh;
    background-color: rgb(172, 255, 175);
    position: absolute;
    top: -10px;
    left: 40vw;
    z-index: -2;
}

.pic1 {
    position: relative;
    right: -750px;
    bottom: 130px;
    width: 40%;
    display: flex;
    justify-content: center;
    align-items: center;
    backdrop-filter: blur(15px);
}

.pic1 img {
    width: 500px;
    height: 390px;
    transform: translate(-20vw, -6vh);
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

.pic1 img:hover {
    animation: moving 3s ease-in forwards infinite;
}

.testimonials {
    width: 100%;
    background-color: var(--bg-color3);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    height: 90vh;
}

.testimonials h1 {
    margin: 0px auto;
    padding-top: 40px;
    font-size: 4rem;
    text-align: center;
}

#login-slot {
    background-color: white;
    height: 95vh;
}

.box {
    width: 60vw;
    margin: 8vh auto;
    margin-bottom: 15vh;
    background-color: white;
    border: solid black 1px;
    min-width: 350px;
}

.review {
    display: flex;
    margin: 5px auto;
    width: 90%;
    flex-direction: column;
    justify-content: center;
    align-items: center;
}

.review img {
    width: 100px;
    height: 100px;
    border-radius: 70px;
    margin: 15px auto;
}

.comment {
    width: 100%;
}

.comment p {
    margin: 4vh 5vw;
    text-align: center;
    font-size: 20px;
}

#login-section {
    width: 100%;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
}

.enter-link {
    text-decoration: none;
    color: black;
    background-color: rgb(172, 255, 175);
    padding: 10px 20px;
    border-radius: 5px;
    display: inline-block;
    margin: 10px;
}

footer {
    background-color: var(--bg-color2);
    padding-top: 15px;
    padding-bottom: 15px;
    color: white;
    font-family: 'Salsa', cursive;
}
</style>