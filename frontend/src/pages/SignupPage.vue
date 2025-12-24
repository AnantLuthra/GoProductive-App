<script setup>
import { onMounted, ref } from 'vue';
import { useRouter } from 'vue-router';
import Headerr from '@/components/Headerr.vue';
import axios from "axios";
import API_BASE_URL from '@/config/api';

const email = ref('');
const password = ref('');
const fullname = ref('');
const qualification = ref('');
const dob = ref();
const router = useRouter();


const handleSubmit = async () => {
    try {
        const response = await axios.post(`${API_BASE_URL}/register`, {
            email: email.value,
            password: password.value,
            fullname: fullname.value,
            dob: dob.value,
            qualification: qualification.value
        });
        
    
        if (response.status === 200){
            alert("Account Created Successfully!");
            router.push('/login');
        }

    } catch (error) {
        
        console.log("Login Error: ", error);
        if (error.response.data.message == "invalid inputs"){
            alert("Invalid Inputs");
        }
        else if (error.response.data.message == "user already exists"){
            alert("Account already exists with this email! Go login, or make account with another email!");
        }
        else if (error.response.data.message == "Invalid date format"){
            alert("Invalid date format");
        }
        else if (error.response.data.message == "Error Creating User"){
            alert("Error Creating User");
        }
        else {
            alert("Something went wrong!!");
        }
    }
}

onMounted(() => {
    const token = localStorage.getItem("token");
    const userrole = localStorage.getItem("role");

    if (token) {
      switch (userrole) {
        case "admin":
          router.push("/admin");
          break;
        case "student":
          router.push("/student");
          break;
        default:
          console.error("Invalid user role in localStorage.");
      }
    }
})

</script>


<template>
    <headerr/>
    <div class="login-container">
        <h1>Welcome to QuizMaster</h1>
        <form @submit.prevent="handleSubmit" class="login-form">
            <label for="email">Email</label>
            <input type="email" id="email" v-model="email" placeholder="Enter your email" required />

            <label for="password">Password</label>
            <input type="password" id="password" v-model="password" placeholder="Enter your password" required />

            <label for="fullname">Full Name</label>
            <input type="text" id="fullname" v-model="fullname" placeholder="Enter your full name" required />

            <label for="qualification">Qualification</label>
            <input type="text" id="qualification" v-model="qualification" placeholder="Enter your qualification" required />

            <label for="dob">Date Of Birth</label>
            <input type="date" id="dob" v-model="dob" required />

            <button type="submit">Register</button>

            <router-link to="/">
                <button type="button" class="register-button">Home</button>
            </router-link>
        </form>
    </div>
</template>

<style scoped>
@import url(../assets/main.css);

* {
    font-family: 'Salsa', cursive;
}

.login-container {
    max-width: 400px;
    margin: 90px auto;
    padding: 20px;
    border: 1px solid #ccc;
    border-radius: 5px;
    box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
    text-align: center;
}

h1 {
    margin-bottom: 20px;
}

.login-form {
    display: flex;
    flex-direction: column;
}

.login-form label {
    margin-bottom: 5px;
    text-align: left;
}

.login-form input {
    margin-bottom: 15px;
    padding: 10px;
    border: 1px solid #ccc;
    border-radius: 3px;
}

.login-form button {
    padding: 10px;
    border: none;
    border-radius: 3px;
    background-color: #28a745;
    color: white;
    cursor: pointer;
}

.login-form button:hover {
    background-color:#218738;
}

.register-button {
    margin-top: 10px;
    background-color: #3cef66;
}

</style>