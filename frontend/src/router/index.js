import { createRouter, createWebHistory } from 'vue-router';


import LoginPage from '@/pages/LoginPage.vue'
import AdminHome from '@/pages/AdminHome.vue';
import StudentHome from '@/pages/StudentHome.vue';
import landing from '@/pages/Landing.vue';
import SignupPage from '@/pages/SignupPage.vue';

const router = createRouter({
    history: createWebHistory(import.meta.env.BASE_URL),
    routes: [
        {
            path: '/',
            name: 'landing',
            component: landing,
        },
        {
            path: '/login',
            name: 'login',
            component: LoginPage,
        },
        {
            path: '/signup',
            name: 'signup',
            component: SignupPage,
        },
        {
            path: '/admin',
            redirect: '/admin/home'
        },
        {
            path: '/admin/home',
            name: 'admin_home',
            component: AdminHome,
        },
        {
            path: '/student',
            redirect: '/student/home'
        },
        {
            path: '/student/home',
            name: 'student_home',
            component: StudentHome,
        },
    ]
})


export default router;