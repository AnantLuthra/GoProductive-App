<script setup>
import { onMounted, ref } from 'vue';
import Headerr from '@/components/Headerr.vue';
import FooterH from '@/components/Footer-h.vue';
import router from '@/router';
import axios from 'axios';
import { useMainStore } from '@/store';
import API_BASE_URL from '@/config/api';

const store = useMainStore();
const stats = ref(null);

const getSystemStats = async () => {
    try {
        const token = localStorage.getItem("token");
        const response = await axios.get(`${API_BASE_URL}/api/admin/UserSummary`, {
            headers: {
                'Authentication-Token': token
            }
        });
        
        stats.value = response.data;
    } catch (error) {
        console.error(`Error: ${error}`);
    }
};

onMounted(async () => {
    const token = localStorage.getItem("token");
    const role = localStorage.getItem('role');
    
    if (!token) {
        router.push('/login');
        return;
    }
    
    if (role && role === "student") {
        router.push("/student");
        return;
    }

    const response = await axios.get(`${API_BASE_URL}/api/student`, {
        headers: {
            'Authentication-Token': token
        }
    });
    store.updateStudentData(response.data);
    
    await getSystemStats();
});
</script>

<template>
    <Headerr :title="store.currStudentData.fullname || 'admin'" />
    <main>
        <div id="studentDetails">
            <h1>🛠️ {{ store.currStudentData['fullname'] }} 🛡️</h1>
            <div>Admin | {{ store.currStudentData['qualification'] }}</div>
        </div>

        <div class="stats-container">
            <h1 class="page-title">System Statistics</h1>
            
            <div v-if="stats" class="stats-grid">
                <!-- Main Stats Cards -->
                <div class="stats-card">
                    <div class="stat-icon">👥</div>
                    <div class="stat-value">{{ stats.total_users }}</div>
                    <div class="stat-label">Total Users</div>
                </div>

                <div class="stats-card">
                    <div class="stat-icon">✅</div>
                    <div class="stat-value">{{ stats.total_tasks }}</div>
                    <div class="stat-label">Total Tasks Created</div>
                </div>

                <div class="stats-card">
                    <div class="stat-icon">📝</div>
                    <div class="stat-value">{{ stats.total_notes }}</div>
                    <div class="stat-label">Total Notes</div>
                </div>

                <div class="stats-card">
                    <div class="stat-icon">📊</div>
                    <div class="stat-value">{{ stats.avg_tasks_per_user }}</div>
                    <div class="stat-label">Average Tasks per User</div>
                </div>

                <div class="stats-card">
                    <div class="stat-icon">🟢</div>
                    <div class="stat-value">{{ stats.active_users_last_7_days }}</div>
                    <div class="stat-label">Active Users (Last 7 Days)</div>
                </div>

                <!-- Task Status Breakdown -->
                <div class="stats-card full-width">
                    <h3 class="card-title">Task Status Breakdown</h3>
                    <div class="breakdown-grid">
                        <div class="breakdown-item">
                            <div class="breakdown-value todo">{{ stats.task_status.todo }}</div>
                            <div class="breakdown-label">Todo</div>
                        </div>
                        <div class="breakdown-item">
                            <div class="breakdown-value in-progress">{{ stats.task_status.in_progress }}</div>
                            <div class="breakdown-label">In Progress</div>
                        </div>
                        <div class="breakdown-item">
                            <div class="breakdown-value completed">{{ stats.task_status.completed }}</div>
                            <div class="breakdown-label">Completed</div>
                        </div>
                    </div>
                </div>

                <!-- Task Priority Breakdown -->
                <div class="stats-card full-width">
                    <h3 class="card-title">Task Priority Distribution</h3>
                    <div class="breakdown-grid">
                        <div class="breakdown-item">
                            <div class="breakdown-value high-priority">{{ stats.task_priority.high }}</div>
                            <div class="breakdown-label">High Priority</div>
                        </div>
                        <div class="breakdown-item">
                            <div class="breakdown-value medium-priority">{{ stats.task_priority.medium }}</div>
                            <div class="breakdown-label">Medium Priority</div>
                        </div>
                        <div class="breakdown-item">
                            <div class="breakdown-value low-priority">{{ stats.task_priority.low }}</div>
                            <div class="breakdown-label">Low Priority</div>
                        </div>
                    </div>
                </div>
            </div>

            <div v-else class="no-data">
                <h2>Unable to load statistics</h2>
            </div>
        </div>
    </main>
    <FooterH />
</template>

<style scoped>
main {
    min-height: 70vh;
    padding: 20px;
}

#studentDetails {
    position: absolute;
    top: 95px;
    left: 50px;
    text-transform: capitalize;
    background-color: rgba(145, 185, 117, 0.119);
    border-radius: 50px;
    width: 350px;
    height: 70px;
    text-align: center;
}

.stats-container {
    margin: 100px auto 50px;
    max-width: 1200px;
    text-align: center;
}

.page-title {
    font-size: 32px;
    margin-bottom: 30px;
    color: #333;
}

.no-data {
    margin-top: 50px;
}

.stats-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 20px;
    margin-top: 30px;
}

.stats-card {
    background: white;
    border: 2px solid #4CAF50;
    border-radius: 10px;
    padding: 25px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.stats-card.full-width {
    grid-column: 1 / -1;
}

.stat-icon {
    font-size: 40px;
    margin-bottom: 10px;
}

.stat-value {
    font-size: 40px;
    font-weight: bold;
    margin-bottom: 8px;
    color: #333;
}

.stat-label {
    font-size: 14px;
    color: #666;
}

.card-title {
    font-size: 20px;
    margin-bottom: 20px;
    color: #333;
}

.breakdown-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 15px;
}

.breakdown-item {
    padding: 15px;
    background: #f5f5f5;
    border-radius: 8px;
}

.breakdown-value {
    font-size: 32px;
    font-weight: bold;
    margin-bottom: 5px;
}

.breakdown-label {
    font-size: 12px;
    color: #666;
}

.breakdown-value.todo {
    color: #6c757d;
}

.breakdown-value.in-progress {
    color: #ffc107;
}

.breakdown-value.completed {
    color: #28a745;
}

.breakdown-value.high-priority {
    color: #dc3545;
}

.breakdown-value.medium-priority {
    color: #ffc107;
}

.breakdown-value.low-priority {
    color: #17a2b8;
}

@media (max-width: 768px) {
    .stats-grid {
        grid-template-columns: 1fr;
    }
    
    .breakdown-grid {
        grid-template-columns: 1fr;
    }
    
    #studentDetails {
        position: relative;
        top: 0;
        left: 0;
        margin: 20px auto;
    }
}
</style>