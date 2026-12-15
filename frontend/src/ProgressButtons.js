import React from "react";
import {connect} from "react-redux";
import {FontAwesomeIcon} from "@fortawesome/react-fontawesome";
import {faCheck, faFloppyDisk, faFolderOpen} from "@fortawesome/free-solid-svg-icons";
import terms from "./terms.json";
import {lastSavedHash, loadProgressFromFile, progressHash, saveProgressToFile} from "./book/store";

export const SaveProgressButton = connect(state => ({book: state.book}))(({book, className = "header-btn"}) => {
  const unsaved = progressHash(book) !== lastSavedHash();
  return <button
    className={`${className} save-progress ${unsaved ? "is-unsaved" : "is-saved"}`}
    title={`${unsaved ? terms.unsaved_changes : terms.progress_saved}. ${terms.progress_only_in_browser}`}
    onClick={saveProgressToFile}
  >
    <span className="save-icon" aria-hidden="true">
      <FontAwesomeIcon icon={faFloppyDisk}/>
      {unsaved ? <span className="status-dot"/> : <span className="status-check"><FontAwesomeIcon icon={faCheck}/></span>}
    </span>
    <span className="header-btn-label">{terms.save_progress}</span>
    <span className="visually-hidden"> ({unsaved ? terms.unsaved_changes : terms.progress_saved})</span>
  </button>;
});

export const LoadProgressButton = ({className = "btn btn-outline-secondary", onDone}) => {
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
        onDone && onDone();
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
    <button className={className} onClick={() => input.current.click()}>
      <FontAwesomeIcon icon={faFolderOpen} fixedWidth/> {terms.load_progress}
    </button>
  </>;
};
