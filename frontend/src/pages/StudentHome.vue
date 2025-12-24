<script setup>
import { ref, onMounted, computed } from 'vue';
import Headerr from '@/components/Headerr.vue';
import FooterH from '@/components/Footer-h.vue';
import router from '@/router';
import { useMainStore } from '@/store';
import axios from 'axios';
import API_BASE_URL from '@/config/api';

const store = useMainStore();
const allTasks = ref([]);
const noTask = ref(false);
const allNotes = ref([]);
const noNote = ref(false);

const tooltip = ref('');
const showTooltip = ref(false);
const tooltipStyle = ref({});
const showTaskForm = ref(false);
const isEditMode = ref(false);
const currentTaskId = ref(null);

const showNoteForm = ref(false);
const isEditNoteMode = ref(false);
const currentNoteId = ref(null);

const priority = ref(null);
const dueDate = ref('');
const title = ref('');
const descriptionn = ref('');
const minDate = ref('');
const status = ref('');

// Note fields
const noteTitle = ref('');
const noteContent = ref('');

// Sorting state
const sortColumn = ref('due_date'); // default sort column
const sortDirection = ref('asc'); // 'asc' or 'desc'

const priorityOrder = {
    'High': 1,
    'Medium': 2,
    'Low': 3
};

const statusOrder = {
    'Todo': 1,
    'In Progress': 2,
    'Done': 3
};

let tooltipTimeout;

const handleMouseEnter = (event, description) => {
    tooltipTimeout = setTimeout(() => {
        tooltip.value = description;
        showTooltip.value = true;
        tooltipStyle.value = {
            top: `${event.clientY - 1}px`,
            left: `${event.clientX - 1}px`
        };
    }, 700);
};

const handleMouseLeave = () => {
    clearTimeout(tooltipTimeout);
    showTooltip.value = false;
};

const toggleSort = (column) => {
    if (sortColumn.value === column) {
        // Toggle direction if same column
        sortDirection.value = sortDirection.value === 'asc' ? 'desc' : 'asc';
    } else {
        // Set new column and default to ascending
        sortColumn.value = column;
        sortDirection.value = 'asc';
    }
};

const showAddTask = () => {
    // Reset form for adding new task
    isEditMode.value = false;
    currentTaskId.value = null;
    title.value = '';
    descriptionn.value = '';
    dueDate.value = '';
    priority.value = null;
    status.value = '';
    showTaskForm.value = !showTaskForm.value;
}

const showAddNote = () => {
    // Reset form for adding new note
    isEditNoteMode.value = false;
    currentNoteId.value = null;
    noteTitle.value = '';
    noteContent.value = '';
    showNoteForm.value = !showNoteForm.value;
}

const deleteTask = async (task_id) => {
    const answer = confirm("Are you sure you want to delete this task?");
    
    if (answer) {
        try {
            const token = localStorage.getItem("token");
            const response = await axios.delete(`${API_BASE_URL}/api/task/delete`,
                {
                    headers: {
                        "Authentication-Token": token,
                    },
                    params: {
                        task_id: task_id
                    }
                }
            );
            alert("Task deleted successfully");
            await getStudentData(); // Refresh the task list
        }
        catch (error) {
            if (error.response?.data?.message) {
                alert(`Error: ${error.response.data.message}`);
            }
            else {
                alert(`Error: ${error}`);
            }
        }
    }
}

const deleteNote = async (note_id) => {
    const answer = confirm("Are you sure you want to delete this note?");
    
    if (answer) {
        try {
            const token = localStorage.getItem("token");
            const response = await axios.delete(`${API_BASE_URL}/api/note/delete`,
                {
                    headers: {
                        "Authentication-Token": token,
                    },
                    params: {
                        note_id: note_id
                    }
                }
            );
            alert("Note deleted successfully");
            await getNotes(); // Refresh the notes list
        }
        catch (error) {
            if (error.response?.data?.message) {
                alert(`Error: ${error.response.data.message}`);
            }
            else {
                alert(`Error: ${error}`);
            }
        }
    }
}

const editTask = (task_id, taskTitle, taskDescription, task_due_date, taskPriority, taskStatus) => {
    // Set form to edit mode
    isEditMode.value = true;
    currentTaskId.value = task_id;
    title.value = taskTitle;
    descriptionn.value = taskDescription;
    
    // Convert date format from "Wed, 24 Dec 2025 00:00:00 GMT" to "YYYY-MM-DD"
    const dateObj = new Date(task_due_date);
    dueDate.value = dateObj.toISOString().split('T')[0];
    
    // Convert priority text to number
    if (taskPriority === 'Low') priority.value = '1';
    else if (taskPriority === 'Medium') priority.value = '2';
    else if (taskPriority === 'High') priority.value = '3';
    
    status.value = taskStatus;
    showTaskForm.value = true;
}

const editNote = (note_id, title, content) => {
    // Set form to edit mode
    isEditNoteMode.value = true;
    currentNoteId.value = note_id;
    noteTitle.value = title;
    noteContent.value = content;
    showNoteForm.value = true;
}

const handleSubmit = async () => {
    try {
        const token = localStorage.getItem("token");
        
        if (isEditMode.value) {
            // Update existing task
            const response = await axios.put(`${API_BASE_URL}/api/task/update/${currentTaskId.value}`,
                {
                    title: title.value,
                    description: descriptionn.value,
                    due_date: dueDate.value,
                    priority: priority.value,
                    status: status.value,
                },
                {
                    headers: {
                        'Authentication-Token': token
                    },
                },
            );
            alert("Task Updated Successfully!");
        } else {
            // Create new task
            const response = await axios.post(`${API_BASE_URL}/api/task/add`,
                {
                    title: title.value,
                    description: descriptionn.value,
                    due_date: dueDate.value,
                    priority: priority.value,
                },
                {
                    headers: {
                        'Authentication-Token': token
                    },
                },
            );
            alert("Task Created Successfully!");
        }
        
        // Reset form and refresh
        title.value = '';
        descriptionn.value = '';
        dueDate.value = '';
        priority.value = null;
        status.value = '';
        
        await getStudentData();
        showTaskForm.value = false;
        isEditMode.value = false;
        currentTaskId.value = null;
    } catch (error) {
        if (error.response?.data?.message == "invalid inputs") {
            alert("Invalid Inputs");
        }
        else {
            alert(`Error: ${error.response?.data?.message || error.message}`);
        }
    }
}

const handleNoteSubmit = async () => {
    try {
        const token = localStorage.getItem("token");
        
        if (isEditNoteMode.value) {
            // Update existing note
            const response = await axios.put(`${API_BASE_URL}/api/note/update/${currentNoteId.value}`,
                {
                    title: noteTitle.value,
                    content: noteContent.value,
                },
                {
                    headers: {
                        'Authentication-Token': token
                    },
                },
            );
            alert("Note Updated Successfully!");
        } else {
            // Create new note
            const response = await axios.post(`${API_BASE_URL}/api/note/add`,
                {
                    title: noteTitle.value,
                    content: noteContent.value,
                },
                {
                    headers: {
                        'Authentication-Token': token
                    },
                },
            );
            alert("Note Created Successfully!");
        }
        
        // Reset form and refresh
        noteTitle.value = '';
        noteContent.value = '';
        
        await getNotes();
        showNoteForm.value = false;
        isEditNoteMode.value = false;
        currentNoteId.value = null;
    } catch (error) {
        if (error.response?.data?.message == "invalid inputs") {
            alert("Invalid Inputs");
        }
        else {
            alert(`Error: ${error.response?.data?.message || error.message}`);
        }
    }
}

const getStudentData = async () => {
    try {
        const token = localStorage.getItem("token");
        const response = await axios.get(`${API_BASE_URL}/api/student`, {
            headers: {
                'Authentication-Token': token
            }
        });
        store.updateStudentData(response.data);

        try {
            const token = localStorage.getItem("token");
            const response = await axios.get(`${API_BASE_URL}/api/task/details`,
                {
                    headers: {
                        "Authentication-Token": token,
                    }
                }
            )
            
            // Check if response contains the "No Tasks Present" message
            if (response.data.message === "No Tasks Present") {
                allTasks.value = [];
                noTask.value = true;
            } else {
                allTasks.value = response.data;
                noTask.value = false;
            }
        }
        catch (error) {
            console.error(`Error: ${error}`);
            allTasks.value = [];
            noTask.value = true;
        }
    }
    catch (error) {
        console.error(`Error ${error}`)
        alert(`Error ${error}`);
    }
}

const getNotes = async () => {
    try {
        const token = localStorage.getItem("token");
        const response = await axios.get(`${API_BASE_URL}/api/note/details`,
            {
                headers: {
                    "Authentication-Token": token,
                }
            }
        )
        
        // Check if response contains the "No Notes Present" message
        if (response.data.message === "No Notes Present") {
            allNotes.value = [];
            noNote.value = true;
        } else {
            allNotes.value = response.data;
            noNote.value = false;
        }
    }
    catch (error) {
        console.error(`Error: ${error}`);
        allNotes.value = [];
        noNote.value = true;
    }
}

const sortedTasks = computed(() => {
    return allTasks.value.slice().sort((a, b) => {
        let comparison = 0;

        if (sortColumn.value === 'due_date') {
            comparison = new Date(a['due_date']) - new Date(b['due_date']);
        } else if (sortColumn.value === 'priority') {
            comparison = priorityOrder[a['priority']] - priorityOrder[b['priority']];
        } else if (sortColumn.value === 'status') {
            comparison = statusOrder[a['status']] - statusOrder[b['status']];
        }

        return sortDirection.value === 'asc' ? comparison : -comparison;
    });
});

onMounted(() => {
    const today = new Date();
    minDate.value = today.toISOString().split('T')[0];

    const token = localStorage.getItem("token");
    const role = localStorage.getItem('role')
    if (!token) {
        router.push('/login');
        return;
    }

    if (role) {
        if (role === "admin") {
            router.push("/admin");
            return
        }
    }

    getStudentData();
    getNotes();
})

</script>

<template>
    <Headerr :title="store.currStudentData.fullname || 'student'" />
    <main>
        <div class="container-wrapper">
            <div class="mainbox">
                <div style="margin: 10px;">
                    <h1 id="mainheading" class="inline">All Tasks</h1>
                    <h1 class="inline">
                        <button @click="showAddTask()">
                            + Add
                        </button>
                    </h1>
                </div>
                <div v-if="noTask">
                    <h2>No Tasks Present!</h2>
                </div>
                <div v-else>
                    <table>
                        <thead>
                            <tr>
                                <th style="width: 5%;">S.No.</th>
                                <th style="width: 10%;">Title</th>
                                <th>
                                    Due Date
                                    <button @click="toggleSort('due_date')" class="sort-btn">
                                        {{ sortColumn === 'due_date' ? (sortDirection === 'asc' ? '▲' : '▼') : '⇅' }}
                                    </button>
                                </th>
                                <th style="width: 15%;">
                                    Priority
                                    <button @click="toggleSort('priority')" class="sort-btn">
                                        {{ sortColumn === 'priority' ? (sortDirection === 'asc' ? '▲' : '▼') : '⇅' }}
                                    </button>
                                </th>
                                <th style="width: 15%;">
                                    Status
                                    <button @click="toggleSort('status')" class="sort-btn">
                                        {{ sortColumn === 'status' ? (sortDirection === 'asc' ? '▲' : '▼') : '⇅' }}
                                    </button>
                                </th>
                                <th>Action</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="(value, key) in sortedTasks" :key="value.task_id"
                                @mouseenter="handleMouseEnter($event, value.description)" @mouseleave="handleMouseLeave">
                                <td>{{ key + 1 }}</td>
                                <td>{{ value['title'] }}</td>
                                <td>{{ value['due_date'] }}</td>
                                <td>{{ value['priority'] }}</td>
                                <td>{{ value['status'] }}</td>
                                <td>
                                    <a class="action-btn" @click.prevent="editTask(value.task_id, value.title, value.description, value.due_date, value.priority, value.status)">Edit</a>
                                    /
                                    <a class="action-btn" @click.prevent="deleteTask(value.task_id)">Delete</a>
                                </td>
                            </tr>
                        </tbody>
                    </table>
                    <div v-if="showTooltip" class="tooltip" :style="tooltipStyle">{{ tooltip }}</div>
                </div>
                <div v-if="showTaskForm" class="login-container">
                    <h1>{{ isEditMode ? 'Edit Task' : 'Create New Task' }}</h1>
                    <form @submit.prevent="handleSubmit" class="new-quiz-form">
                        <label for="timeDuration">Title</label>
                        <input type="text" id="timeDuration" placeholder="Task Name" v-model="title" required />

                        <label for="remarks">Description</label>
                        <textarea id="remarks" v-model="descriptionn" placeholder="Enter description" required></textarea>

                        <label for="dateOfQuiz">Due Date</label>
                        <input type="date" id="dateOfQuiz" v-model="dueDate" :min="minDate" required />

                        <label for="chapter">Priority</label>
                        <select id="chapter" v-model="priority" required>
                            <option key="1" value="1">Low</option>
                            <option key="2" value="2">Medium</option>
                            <option key="3" value="3">High</option>
                        </select>

                        <label v-if="isEditMode" for="status">Status</label>
                        <select v-if="isEditMode" id="status" v-model="status" required>
                            <option value="Todo">Todo</option>
                            <option value="In Progress">In Progress</option>
                            <option value="Done">Done</option>
                        </select>

                        <button type="submit">{{ isEditMode ? 'Update' : 'Create Task' }}</button>
                        <button type="button" @click="showTaskForm = false">Cancel</button>
                    </form>
                </div>
            </div>
            
            <div class="notes-box">
                <div style="margin: 10px;">
                    <h1 class="inline">Notes</h1>
                    <h1 class="inline">
                        <button @click="showAddNote()">
                            + Add
                        </button>
                    </h1>
                </div>
                <div v-if="noNote">
                    <h2>No Notes Present!</h2>
                </div>
                <div v-else>
                    <table>
                        <thead>
                            <tr>
                                <th style="width: 10%;">S.No.</th>
                                <th style="width: 40%;">Title</th>
                                <th>Action</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="(note, index) in allNotes" :key="note.note_id"
                                @mouseenter="handleMouseEnter($event, note.content)" @mouseleave="handleMouseLeave">
                                <td>{{ index + 1 }}</td>
                                <td>{{ note.title }}</td>
                                <td>
                                    <a class="action-btn" @click.prevent="editNote(note.note_id, note.title, note.content)">Edit</a>
                                    /
                                    <a class="action-btn" @click.prevent="deleteNote(note.note_id)">Delete</a>
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>
                <div v-if="showNoteForm" class="note-form-container">
                    <h1>{{ isEditNoteMode ? 'Edit Note' : 'Create New Note' }}</h1>
                    <form @submit.prevent="handleNoteSubmit" class="new-quiz-form">
                        <label for="noteTitle">Title</label>
                        <input type="text" id="noteTitle" placeholder="Note Title" v-model="noteTitle" required />

                        <label for="noteContent">Content</label>
                        <textarea id="noteContent" v-model="noteContent" placeholder="Enter note content" required rows="8"></textarea>

                        <button type="submit">{{ isEditNoteMode ? 'Update' : 'Create Note' }}</button>
                        <button type="button" @click="showNoteForm = false">Cancel</button>
                    </form>
                </div>
            </div>
        </div>
    </main>
    <FooterH />
</template>

<style scoped>
.container-wrapper {
    display: flex;
    gap: 20px;
    margin: 50px auto;
    width: 95vw;
}

.mainbox {
    width: 70%;
    border: 2px solid black;
    border-radius: 20px;
    min-height: 30vh;
    text-align: center;
    position: relative;
}

.notes-box {
    width: 30%;
    border: 2px solid black;
    border-radius: 20px;
    min-height: 30vh;
    text-align: center;
    position: relative;
}

#mainheading {
    text-align: center;
    margin: 12px;
}

.mainbox table,
.notes-box table {
    border-collapse: collapse;
    width: 90%;
    margin: 20px auto;
}

.mainbox th,
.mainbox td,
.notes-box th,
.notes-box td {
    border: 1px solid #cccbcb;
    padding: 8px;
    text-align: left;
}

.mainbox th,
.notes-box th {
    background-color: #f2f2f2;
    color: #333;
}

.mainbox tr:hover,
.notes-box tr:hover {
    background-color: #e3e2e2;
}

button {
    padding: 10px 20px;
    border: none;
    border-radius: 5px;
    background-color: #4CAF50;
    color: white;
    cursor: pointer;
    font-size: 16px;
}

button:hover {
    background-color: #45a049;
    box-shadow: 8px 12px 16px rgba(0, 0, 0, 0.2);
}

.sort-btn {
    padding: 2px 6px;
    margin-left: 5px;
    font-size: 12px;
    background-color: #007bff;
    border-radius: 3px;
}

.sort-btn:hover {
    background-color: #0056b3;
    box-shadow: none;
}

.action-btn {
    color: #007bff;
    text-decoration: none;
    cursor: pointer;
}

.action-btn:hover {
    text-decoration: underline;
    color: #0056b3;
}

.tooltip {
    position: absolute;
    background-color: #333;
    color: #fff;
    padding: 5px 10px;
    border-radius: 5px;
    z-index: 1000;
    white-space: nowrap;
    max-width: 300px;
    word-wrap: break-word;
}

.login-container,
.note-form-container {
    width: 300px;
    margin: 20px auto;
    padding: 20px;
    border: 1px solid #ccc;
    background-color: rgba(255, 255, 255, 0.95);
    backdrop-filter: blur(5px);
    border-radius: 5px;
    box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
    text-align: center;
    position: absolute;
    top: 80px;
    left: 50%;
    transform: translateX(-50%);
    z-index: 100;
}

h1 {
    margin-bottom: 5px;
    font-size: 20px;
}

.new-quiz-form {
    display: flex;
    flex-direction: column;
}

.new-quiz-form label {
    margin-bottom: 5px;
    text-align: left;
    font-size: 14px;
}

.new-quiz-form input,
.new-quiz-form select,
.new-quiz-form textarea {
    margin-bottom: 12px;
    padding: 6px;
    border: 1px solid #ccc;
    border-radius: 3px;
    font-size: 13px;
}

.new-quiz-form button {
    padding: 5px;
    margin-top: 7px;
    border: none;
    border-radius: 3px;
    background-color: #28a745;
    color: white;
    cursor: pointer;
    font-size: 14px;
}

.new-quiz-form button:hover {
    background-color: #218738;
}
</style>