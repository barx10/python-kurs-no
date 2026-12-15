import React from "react";
import {connect} from "react-redux";
import {FontAwesomeIcon} from "@fortawesome/react-fontawesome";
import {faFolderOpen, faSave} from "@fortawesome/free-solid-svg-icons";
import terms from "./terms.json";
import {lastSavedHash, loadProgressFromFile, progressHash, saveProgressToFile} from "./book/store";

export const SaveProgressButton = connect(state => ({book: state.book}))(({book}) => {
  const unsaved = progressHash(book) !== lastSavedHash();
  return <button
    className={`btn btn-sm ${unsaved ? "btn-warning" : "btn-outline-success"}`}
    title={terms.progress_only_in_browser}
    onClick={saveProgressToFile}
  >
    <FontAwesomeIcon icon={faSave}/> {terms.save_progress}
    {" "}<small>{unsaved ? `(${terms.unsaved_changes})` : `(${terms.progress_saved})`}</small>
  </button>;
});

export const LoadProgressButton = () => {
  const input = React.useRef();
  return <>
    <input
      ref={input}
      type="file"
      accept=".json,application/json"
      style={{display: "none"}}
      onChange={async (e) => {
        const file = e.target.files[0];
        e.target.value = "";
        if (!file || !window.confirm(terms.load_progress_confirm)) {
          return;
        }
        try {
          await loadProgressFromFile(file);
        } catch (error) {
          window.alert(error.message);
        }
      }}
    />
    <button className="btn btn-primary" onClick={() => input.current.click()}>
      <FontAwesomeIcon icon={faFolderOpen}/> {terms.load_progress}
    </button>
  </>;
};
