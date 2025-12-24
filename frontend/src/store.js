import { defineStore } from 'pinia';
import axios from 'axios';

export const useMainStore = defineStore('main', {
  state: () => ({
    viewType: 'default',
    currStudentData: {},
    currAddSub: undefined,   // subject id in which we wanna add new chapter.
    forReload: 1,
    currentChapter: {},
    quizView: 'default',   // View variable for admin quiz page
    adminAllQuizes: {},  // all quiz data for admin quiz page
    noQuiz: false,  // check variable - if no quizes present in admin quiz page.
    studenthomeView: 'default',  // Student home page view variable.
    GiveQuizid: {},
    allcurrentQuizQuestions: {},
    quizCurrentQuestionIndex: 0,
  }),
  actions: {
    setViewType(newViewType) {
      this.viewType = newViewType;
    },

    // Used to store current student data. In student home page.
    updateStudentData(newData) {
      this.currStudentData = newData;
    },

    // Used when adding new subject, updated from main page and subject id is fetched from here by add subject component.
    // Also used in admin quiz page while adding question to a quiz. this variable stores quiz id of it.. and this id is fetched by addquestion component.
    updateCurrAddSubb(subID) {
      this.currAddSub = subID;
    },

    // For reloading page by changing a active argument in a component. Used in admin main component.
    reloadPage(new1) {
      this.forReload += new1;
    },

    // Chapter or something that has to be updated - its values is stored in it .. & accessed by edit component.
    updateCurrentChapter(chapter) {
      this.currentChapter = chapter;
    },

    // Used for changing components as this variable is changed from anywhere(component, or main admin quiz page.)
    updateQuizView(view) {
      this.updateAdminAllQuizes();
      if (this.adminAllQuizes == {}) {
        this.noQuiz = true;
      }
      else {
        this.noQuiz = false;
      }
      this.quizView = view;
      console.log("Tried to change var")
    },

    // All quizes data is stored in it, for usage of admin quiz page.
    async updateAdminAllQuizes() {
      try {
        const token = localStorage.getItem("token");
        const response = await axios.get("http://127.0.0.1:5000/api/quiz/details",
          {
            headers: {
              "Authentication-Token": token,
            }
          }
        )
        this.adminAllQuizes = response.data;
      }
      catch (error) {
        if (error.response.data.message === "No Quizes Present") {
          this.adminAllQuizes = {}
          this.noQuiz = true
        }
        else {
          console.error(`Error: ${error}`);
          alert(`Error: ${error}`);
        }
      }
    },

    // Function to update student home page view state.
    updateStudentHomeView(view){    
      this.studenthomeView = view;
    },

    updateGiveQuizid(data){
      this.GiveQuizid = data;
    },

    updateCurrrentQuizQuestions(question){
      this.allcurrentQuizQuestions = question
    },

    updateCurrentQuestionId(id){
      this.quizCurrentQuestionIndex = id;
    },
    
    clearQuizState() {
      this.allcurrentQuizQuestions = [];
    },
  },
});