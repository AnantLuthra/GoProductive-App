<script setup>
import { onMounted, ref } from 'vue';
import { useRouter } from 'vue-router';
import Headerr from '@/components/Headerr.vue';
import axios from "axios";
import API_BASE_URL from '@/config/api';

const email = ref('');
const password = ref('');
const router = useRouter();


const handleSubmit = async () => {
    try {
        const response = await axios.post(`${API_BASE_URL}/login`, {
            email: email.value,
            password: password.value
        });


        // Setting token and user role.
        const access_token = response.data.token;
        const role = response.data.role;

        localStorage.setItem('token', access_token);
        localStorage.setItem('role', role);

        if (role === 'admin'){
            router.push('/admin')
        }
        else if (role === 'student'){
            router.push('/student')
        }
        else{
            console.error("Unknown user role!!")
            alert("Unknown user role!!")
        }

    } catch (error) {
        
        console.log("Login Error: ", error);
        if (error.response.data.message == "invalid email"){
            alert("Invalid Email");
        }
        else if (error.response.data.message == "password wrong"){
            alert("Wrong Password: Try Again!!");
        }
        else if (error.response.data.message == "invalid inputs"){
            alert("Invalid Input!!");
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
        <h1>Welcome back to GoProductive</h1>
        <form @submit.prevent="handleSubmit" class="login-form">
            <label for="email">Email</label>
            <input type="email" id="email" v-model="email" placeholder="Enter your email" required />

            <label for="password">Password</label>
            <input type="password" id="password" v-model="password" placeholder="Enter your password" required />

            <button type="submit">Login</button>

            <router-link to="/signup">
                <button type="button" class="register-button">Register as User</button>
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
    margin: 120px auto;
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