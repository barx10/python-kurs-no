import {applyMiddleware, combineReducers, compose, createStore} from "redux";
import thunk from "redux-thunk";
import logger from "redux-logger";
import {connect} from "react-redux";
import {dispatcher, redact, TextContainer} from "./frontendlib";
import {bookReducer, currentStep, localStore, navigate} from "./book/store";
import _ from "lodash";

const {delegateReducer} = redact("root");

TextContainer.connect = connect;

const saveToLocalStoreMiddleware = store => next => async (action) => {
  // first call the next middleware function in the chain; we want the state to be updated so that, when we should
  // update the storage, we have the values that we need.
  next(action);
  const {user, editorContent} = store.getState().book;
  if (!user.uid) {  // still in initial loading stage
    return;
  }
  // Save the data in the same shape as in firebase
  await localStore.setItem('user', {editorContent, ...user});
};

const reducer = delegateReducer(
  combineReducers({
    book: bookReducer,
  })
);

// noinspection JSUnresolvedVariable
const composeEnhancers = window.__REDUX_DEVTOOLS_EXTENSION_COMPOSE__ || compose;

export const store = createStore(
  reducer,
  composeEnhancers(
    applyMiddleware(
      thunk,
      logger,
      saveToLocalStoreMiddleware,
    ),
  )
);

dispatcher.store = store;
redact.store = store;
window.reduxStore = store;

navigate();
