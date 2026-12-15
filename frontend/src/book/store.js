import {ipush, iremove, iset, redact} from "../frontendlib";
import {animateScroll, scroller} from "react-scroll";
import _ from "lodash";
import {terminalRef} from "../RunCode";
import pagesUrl from "./pages.json.load_by_url"
import axios from "axios";
import terms from "../terms.json"
import pRetry from 'p-retry';
import localforage from "localforage";

const initialState = {
  error: null,
  savedAt: null,
  route: "main",
  previousRoute: "main",
  pages: {
    loading_placeholder: {
      title: terms.loading_wait,
      slug: "loading_placeholder",
      index: 0,
      steps: [
        {
          index: 0,
          text: "",
          hints: [],
          name: "loading_placeholder",
          solution: null,
          requirements: null,
        }
      ],
    },
  },
  pageSlugsList: ["loading_placeholder"],
  user: {
    uid: null,
    email: "",
    developerMode: false,
    pagesProgress: {
      loading_placeholder: {
        step_name: "loading_placeholder",
      }
    },
    pageSlug: "loading_placeholder",
  },
  processing: false,
  running: false,
  editorContent: "",
  specialMessages: [],
  pastSpecialMessages: [],
  assessmentOpen: false,
  assistant: {
    numHints: 0,
    messageSections: [],
    requestingSolution: 0,
    lastSeenMessageSections: [],
  },
  prediction: {
    choices: null,
    answer: "",
    wrongAnswers: [],
    userChoice: "",
    state: "hidden",
    codeResult: {},
  },
  questionWizard: {
    messages: [],
    requestExpectedOutput: false,
    expectedOutput: "",
  }
};


const {reducer, makeAction, setState, localState, statePush} = redact('book', initialState, {dispatched: true});

export {reducer as bookReducer, setState as bookSetState, localState as bookState, statePush as bookStatePush};

const isLoaded = (state) => state.user.uid && state.pageSlugsList.length > 1

export const currentPage = (state = localState) => {
  if (!isLoaded(state)) {
    return initialState.pages.loading_placeholder;
  }
  return state.pages[state.user.pageSlug];
};

const pageProgress = (state = localState) => {
  if (!isLoaded(state)) {
    return initialState.user.pagesProgress.loading_placeholder;
  }
  return state.user.pagesProgress[state.user.pageSlug];
};

export const currentStepName = (state = localState) => pageProgress(state).step_name;
export const currentStep = (state = localState) =>
  _.find(currentPage(state).steps, {name: currentStepName(state)});

export const setPage = (page_slug) => {
  setState("user.pageSlug", page_slug);
  setState("assistant", initialState.assistant);
  afterSetPage(page_slug);
};

const afterSetPage = (pageSlug, state = localState) => {
    setTimeout(() =>
      scroller.scrollTo(`step-text-${currentStep(state).index}`, {
        delay: 0,
        duration: 0,
        offset: -60,
      }),
    120,
  )
  window.location.hash = pageSlug;
}

export const specialHash = (hash) => ["toc", "ide", "question"].includes(hash);

export const navigate = () => {
  const hash = window.location.hash.substring(1);
  setState("previousRoute", localState.route)
  if (specialHash(hash)) {
    setState("route", hash);
  } else if (_.includes(localState.pageSlugsList, hash)) {
    setState("route", "main");
    setPage(hash);
  }
};
window.addEventListener("hashchange", navigate);

export const setPageIndex = (pageIndex) => {
  setPage(localState.pageSlugsList[pageIndex]);
};

export const movePage = (delta) => {
  setPageIndex(currentPage().index + delta);
};

export const moveStep = (delta) => {
  const stepIndex = currentStep().index + delta;
  const step = currentPage().steps[stepIndex];
  if (!step) {
    return;
  }

  if (delta > 0) {
    animateStep(stepIndex);
  }
  setUserState(["pagesProgress", localState.user.pageSlug, "step_name"], step.name);
  setState("assistant", initialState.assistant);
};

const animateStep = (stepIndex) => {
  const stepDiv = document.getElementById(`step-text-${stepIndex}`);
  if (stepDiv) {
    stepDiv.style.animation = 'next-step-transition 0.7s ease-out, next-step-flash 3s ease-out 0.7s';
  }
}

const loadPages = makeAction(
  "LOAD_PAGES",
  (state, {value: {pages, pageSlugsList}}) => {
    return loadUserAndPages({
      ...state,
      pages,
      pageSlugsList,
    });
  },
)

export function setEditorContent(editorContent) {
  setState("editorContent", editorContent);
}

pRetry(() => axios.get(pagesUrl), {retries: 3})
  .then((response) => loadPages(response.data));

const loadUser = makeAction(
  "LOAD_USER",
  (state, {value: {editorContent, ...user}}) => {
    state = iset(state, "editorContent", state.editorContent || editorContent || "");
    return loadUserAndPages({...state, user}, state.user);
  },
);

// Reset state to clear out user data
export const signOut = makeAction(
  "SIGN_OUT",
  (state) => {
    return loadUserAndPages({
      ...state,
      editorContent: "",
      user: {
        ...initialState.user,
        // Avoid an empty user.uid so that this cleared state is saved to the local store,
        // so signing out has an effect even when offline.
        ...initialUser,
        // Stay on the current page, rather than the initial loading_placeholder which breaks.
        pageSlug: state.user.pageSlug,
      }
    }, {});
  },
);

export const initialUser = {uid: "__futurecoder_offline__"}

export const localStore = localforage.createInstance({name: "futurecoder"});

const loadUserFromLocalStorePromise = localStore.getItem("user").then(user => {
  loadUser(user || initialUser);
});

const setUserState = (path, value) => {
  if (typeof path === "string") {
    path = [path];
  }
  setState(["user", ...path], value);
};

let loadedPromiseResolve;
export const loadedPromise = new Promise((resolve) => {loadedPromiseResolve = resolve});

const loadUserAndPages = (state, previousUser = {}) => {
  if (!isLoaded(state)) {
    return state;
  }
  let {
    user: {pagesProgress, pageSlug, developerMode},
    pages,
    pageSlugsList
  } = state;

  developerMode = developerMode || previousUser.developerMode || false;

  const hash = window.location.hash.substring(1);

  if (!pageSlug) {
    if (previousUser.uid && previousUser.pageSlug !== "loading_placeholder") {
      pageSlug = previousUser.pageSlug;
    } else if (_.includes(pageSlugsList, hash)) {
      pageSlug = hash;
    } else {
      // Check URL parameters for legacy URLs, otherwise default to first page
      pageSlug = new URLSearchParams(window.location.search).get('page') || pageSlugsList[0];
    }
  }

  pagesProgress = {...(pagesProgress || {})};
  pageSlugsList.forEach(slug => {
    const steps = pages[slug].steps;
    let step_name = pagesProgress[slug]?.step_name || steps[0].name;
    const progress = previousUser.pagesProgress?.[slug];
    if (progress) {
      const findStepIndex = (name) => _.find(steps, {name})?.index || 0
      const previousIndex = findStepIndex(progress.step_name);
      const currentIndex =  findStepIndex(step_name);
      if (previousIndex > currentIndex) {
        step_name = progress.step_name;
      }
    }
    pagesProgress[slug] = {step_name};
  });

  state = {...state, user: {...state.user, pagesProgress, pageSlug, developerMode}};
  if (!specialHash(hash)) {
    afterSetPage(pageSlug, state);
  }

  loadedPromiseResolve();

  return state;
}

export const showHint = makeAction(
  'SHOW_HINT',
  (state) => iset(state, "assistant.numHints", state.assistant.numHints + 1),
);

export const openAssessment = makeAction(
  'OPEN_ASSESSMENT',
  (state) => {
    state = iset(state, "assessmentOpen", true);
    state = iset(state, "assistant.lastSeenMessageSections", state.assistant.messageSections);
    return state;
  },
);

export const scrollToNextStep = () => {
  setTimeout(() =>
      scroller.scrollTo(`step-text-${currentStep().index}`, {
        duration: 1000,
        smooth: true,
        offset: -60,
      }),
    500,
  )
};

export const ranCode = makeAction(
  'RAN_CODE',
  (state, {value}) => {
    const prediction = currentStep(state).prediction;

    if (value.passed) {
      scrollToNextStep();

      state = {
        ...state,
        assistant: initialState.assistant,
        prediction: {
          ...prediction,
          userChoice: "",
          wrongAnswers: [],
          state: prediction.choices ? "waiting" : "hidden",
          codeResult: value,
        },
      };

      if (prediction.choices) {
        const scrollInterval = setInterval(() => {
          animateScroll.scrollToBottom({duration: 30, container: terminalRef.current.terminalRoot.current});
        }, 30);
        setTimeout(() => clearInterval(scrollInterval), 1300);
      }
    }

    if (state.route === "question") {
      if (value.question_wizard_status === "expected_output") {
        state = iset(state, "questionWizard.requestExpectedOutput", true);
        state = iset(state, "questionWizard.messages", []);
      } else if (value.question_wizard_status === "messages") {
        state = iset(state, "questionWizard.messages", value.messages);
      }
    } else {
      state = iset(state, "assistant.messageSections", value.message_sections);
      if (state.assessmentOpen) {
        state = iset(state, "assistant.lastSeenMessageSections", value.message_sections);
      }
    }

    return state;
  },
);

// 'Special messages' currently only means the "don't copy" popup.
// It used to be all kinds of messages, but those coming from the Python checker
// (now called 'messageSections') have been moved into the assistant.
const addSpecialMessageToState = (state, message) => {
  if (message && state.pastSpecialMessages.indexOf(message) === -1) {
      animateScroll.scrollToBottom({duration: 1000, delay: 500});
      state = ipush(state, "specialMessages", message);
      state = ipush(state, "pastSpecialMessages", message);
    }
  return state;
}

export const addSpecialMessage = makeAction(
  'ADD_SPECIAL_MESSAGE',
  (state, {value}) => addSpecialMessageToState(state, value)
)

export const closeSpecialMessage = makeAction(
  'CLOSE_SPECIAL_MESSAGE',
  (state, {value}) => iremove(state, "specialMessages", value)
)

export const revealSolutionToken = makeAction(
  "REVEAL_SOLUTION_TOKEN",
  (state) => {
    const solution_path = ["pages", state.user.pageSlug, "steps", currentStep(state).index, "solution"];
    const indices_path = [...solution_path, "maskedIndices"]
    const indices = _.get(state, indices_path);
    if (!indices.length) {
      return state;
    }
    state = iremove(state, indices_path, 0);
    state = iset(state, [...solution_path, "mask", indices[0]], false);
    return state;
  }
)

export const setDeveloperMode = (value) => {
  setUserState("developerMode", value);
}

const PROGRESS_FORMAT = "python-kurs-no";
const SAVED_KEY = "python-kurs-no.sist_lagret";

// Det som lagres i fremgangsfilen
export const progressSnapshot = (state = localState) => ({
  pageSlug: state.user.pageSlug,
  pagesProgress: state.user.pagesProgress,
  editorContent: state.editorContent || "",
});

export const progressHash = (state = localState) => {
  const text = JSON.stringify(progressSnapshot(state));
  let hash = 0;
  for (let i = 0; i < text.length; i++) {
    hash = (hash * 31 + text.charCodeAt(i)) | 0;
  }
  return String(hash);
};

export const lastSavedHash = () => window.localStorage.getItem(SAVED_KEY);

export const saveProgressToFile = () => {
  const data = {format: PROGRESS_FORMAT, version: 1, savedAt: new Date().toISOString(), ...progressSnapshot()};
  const blob = new Blob([JSON.stringify(data, null, 2)], {type: "application/json"});
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = `python-fremgang-${data.savedAt.slice(0, 10)}.json`;
  document.body.appendChild(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
  window.localStorage.setItem(SAVED_KEY, progressHash());
  // Utløser ny rendering slik at knappen viser at alt er lagret
  setState("savedAt", data.savedAt);
};

const importProgress = makeAction(
  "IMPORT_PROGRESS",
  (state, {value: {editorContent, ...user}}) => {
    state = iset(state, "editorContent", editorContent || "");
    return loadUserAndPages({...state, user: {...initialState.user, ...initialUser, ...user}}, {});
  },
);

export const loadProgressFromFile = async (file) => {
  let data;
  try {
    data = JSON.parse(await file.text());
  } catch {
    throw new Error(terms.load_progress_invalid);
  }
  if (data?.format !== PROGRESS_FORMAT || typeof data.pagesProgress !== "object" || !data.pagesProgress) {
    throw new Error(terms.load_progress_invalid);
  }
  const {pageSlug, pagesProgress, editorContent} = data;
  importProgress({pageSlug, pagesProgress, editorContent});
  window.localStorage.setItem(SAVED_KEY, progressHash());
  setState("savedAt", new Date().toISOString());
};

export const reorderSolutionLines = makeAction(
  "REORDER_SOLUTION_LINES",
  (state, {startIndex, endIndex}) => {
    const path = ["pages", state.user.pageSlug, "steps", currentStep(state).index, "solution", "lines"];
    const result = Array.from(_.get(state, path));
    const [removed] = result.splice(startIndex, 1);
    result.splice(endIndex, 0, removed);
    return iset(state, path, result);
  },
  (startIndex, endIndex) => ({startIndex, endIndex})
)

export function logEvent(name, data = {}) {
  console.log("Logging event", name, data);
}

export function postCodeEntry(codeEntry) {
  // Disabling for now because this data isn't used.
  // const {user: {developerMode}, route, assistant: {numHints, requestingSolution}} = localState;
  // codeEntry = {
  //   ...codeEntry,
  //   state: {
  //     developerMode,
  //     page_route: route,
  //     num_hints: numHints,
  //     requesting_solution: requestingSolution,
  //   },
  //   timestamp: new Date().toISOString(),
  // };
  // console.log("Posting code entry", codeEntry);
  // if (isProduction) {
  //   databaseRequest("POST", codeEntry, "code_entries").catch(e => console.error(e));
  // }
}
