import React from "react";
import Popup from "reactjs-popup";
import {FontAwesomeIcon} from "@fortawesome/react-fontawesome";
import {faCheck, faPalette} from "@fortawesome/free-solid-svg-icons";
import "ace-builds/src-noconflict/theme-tomorrow_night";
import "ace-builds/src-noconflict/theme-tomorrow";
import "ace-builds/src-noconflict/theme-monokai";
import "ace-builds/src-noconflict/theme-dracula";
import "ace-builds/src-noconflict/theme-solarized_dark";
import "ace-builds/src-noconflict/theme-solarized_light";
import "ace-builds/src-noconflict/theme-nord_dark";
import "ace-builds/src-noconflict/theme-gruvbox";

// Fargetemaer for editoren og skallet. Ace står for fargene på selve koden,
// resten styres av CSS-variablene under, som settes på .ide-elementet.
const dark = {
  border: "rgba(148, 163, 184, 0.14)",
  toolbar: "rgba(255, 255, 255, 0.03)",
  chip: "rgba(148, 163, 184, 0.14)",
  chipHover: "rgba(148, 163, 184, 0.26)",
  line: "rgba(148, 163, 184, 0.08)",
};

const light = {
  border: "rgba(15, 23, 42, 0.10)",
  toolbar: "rgba(15, 23, 42, 0.03)",
  chip: "rgba(15, 23, 42, 0.06)",
  chipHover: "rgba(15, 23, 42, 0.12)",
  line: "rgba(15, 23, 42, 0.045)",
};

export const codeThemes = [
  {
    id: "natt", name: "Natt", ace: "tomorrow_night", tone: "dark",
    bg: "var(--code-bg)", fg: "#e2e8f0", muted: "#64748b", caret: "#fbbf24",
    selection: "rgba(59, 130, 246, 0.35)", error: "#f87171", ...dark,
  },
  {
    id: "dag", name: "Dag", ace: "tomorrow", tone: "light",
    bg: "#ffffff", fg: "#1f2937", muted: "#94a3b8", caret: "#2563eb",
    selection: "rgba(37, 99, 235, 0.18)", error: "#dc2626", ...light,
  },
  {
    id: "monokai", name: "Monokai", ace: "monokai", tone: "dark",
    bg: "#272822", fg: "#f8f8f2", muted: "#75715e", caret: "#f8f8f0",
    selection: "rgba(117, 113, 94, 0.45)", error: "#f92672", ...dark,
  },
  {
    id: "dracula", name: "Dracula", ace: "dracula", tone: "dark",
    bg: "#282a36", fg: "#f8f8f2", muted: "#6272a4", caret: "#ff79c6",
    selection: "rgba(98, 114, 164, 0.45)", error: "#ff5555", ...dark,
  },
  {
    id: "nord", name: "Nord", ace: "nord_dark", tone: "dark",
    bg: "#2e3440", fg: "#d8dee9", muted: "#616e88", caret: "#88c0d0",
    selection: "rgba(136, 192, 208, 0.25)", error: "#bf616a", ...dark,
  },
  {
    id: "gruvbox", name: "Gruvbox", ace: "gruvbox", tone: "dark",
    bg: "#282828", fg: "#ebdbb2", muted: "#928374", caret: "#fabd2f",
    selection: "rgba(146, 131, 116, 0.4)", error: "#fb4934", ...dark,
  },
  {
    id: "solarisert-mork", name: "Solarisert mørk", ace: "solarized_dark", tone: "dark",
    bg: "#002b36", fg: "#93a1a1", muted: "#586e75", caret: "#b58900",
    selection: "rgba(88, 110, 117, 0.45)", error: "#dc322f", ...dark,
  },
  {
    id: "solarisert-lys", name: "Solarisert lys", ace: "solarized_light", tone: "light",
    bg: "#fdf6e3", fg: "#586e75", muted: "#93a1a1", caret: "#cb4b16",
    selection: "rgba(147, 161, 161, 0.3)", error: "#dc322f", ...light,
  },
];

const STORAGE_KEY = "kodefarge";
const EVENT = "kodefarge-endret";

function findTheme(id) {
  return codeThemes.find(theme => theme.id === id) || codeThemes[0];
}

function readStored() {
  try {
    return localStorage.getItem(STORAGE_KEY);
  } catch (e) {
    return null;
  }
}

export function setCodeTheme(id) {
  try {
    localStorage.setItem(STORAGE_KEY, id);
  } catch (e) {
    // Lagring kan være slått av, da gjelder valget bare til siden lastes på nytt
  }
  window.dispatchEvent(new CustomEvent(EVENT, {detail: id}));
}

export function useCodeTheme() {
  const [id, setId] = React.useState(readStored);
  React.useEffect(() => {
    const onChange = (event) => setId(event.detail);
    const onStorage = (event) => {
      if (event.key === STORAGE_KEY) {
        setId(event.newValue);
      }
    };
    window.addEventListener(EVENT, onChange);
    window.addEventListener("storage", onStorage);
    return () => {
      window.removeEventListener(EVENT, onChange);
      window.removeEventListener("storage", onStorage);
    };
  }, []);
  return findTheme(id);
}

// CSS-variablene som .ide-elementet får for et tema
export function codeThemeStyle(theme) {
  return {
    "--ide-bg": theme.bg,
    "--ide-fg": theme.fg,
    "--ide-muted": theme.muted,
    "--ide-caret": theme.caret,
    "--ide-selection": theme.selection,
    "--ide-error": theme.error,
    "--ide-border": theme.border,
    "--ide-toolbar": theme.toolbar,
    "--ide-chip": theme.chip,
    "--ide-chip-hover": theme.chipHover,
    "--ide-line": theme.line,
  };
}

export function CodeThemePicker({current}) {
  return <Popup
    trigger={
      <button className="full-ide-button theme-button" title="Bytt farger i kodevinduet"
              aria-label="Bytt farger i kodevinduet">
        <FontAwesomeIcon icon={faPalette}/>
      </button>}
    position="bottom right"
    arrow={false}
    offsetY={8}
    className="fc-dropdown"
  >
    {close => <div className="menu-popup theme-menu" role="menu">
      <div className="menu-heading">Farger i kodevinduet</div>
      {codeThemes.map(theme =>
        <button
          key={theme.id}
          className={"menu-item" + (theme.id === current.id ? " active" : "")}
          role="menuitemradio"
          aria-checked={theme.id === current.id}
          onClick={() => {
            setCodeTheme(theme.id);
            close();
          }}
        >
          <span className="theme-swatch" style={{background: theme.bg}}>
            <span style={{background: theme.caret}}/>
            <span style={{background: theme.fg}}/>
            <span style={{background: theme.error}}/>
          </span>
          <span className="theme-name">{theme.name}</span>
          {theme.id === current.id && <FontAwesomeIcon icon={faCheck} className="theme-check"/>}
        </button>
      )}
    </div>}
  </Popup>;
}
