<script setup>
import { ref } from 'vue';

const contactEmail = ref('mail.anantluthra@gmail.com');

</script>

<template>
    <footer id="contact-us" class="all-center">
            <p>For queries: Mail Us <a style="font-size: 22px;" :href="'mailto:' + contactEmail">📧</a></p>
            <p>Copyright &copy; GoProductive.com</p>
    </footer>
</template>


<style scoped>
@import url(../assets/main.css);

footer {
    margin-top: 60px;
    background-color: var(--bg-color2);
    padding-top: 15px;
    padding-bottom: 15px;
    color: white;
    font-family: 'Salsa', cursive;
}
</style>