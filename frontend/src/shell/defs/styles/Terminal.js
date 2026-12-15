const mono = 'ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace'

const terminalStyles = {
  container: {
    maxWidth: '100%', // Fill parent before overflowing
    maxHeight: '100%', // Fill parent before overflowing
    overflow: 'auto',
    cursor: 'text',
    background: 'transparent',
  },
  content: {
    padding: '14px 18px 18px',
    height: '100%',
    fontSize: '14.5px',
    color: 'var(--ide-fg)',
    fontFamily: mono
  },
  inputArea: {
    display: 'inline-block',
    width: 'calc(100% - 2.5em)'
  },
  promptLabel: {},
  input: {
    border: '0',
    padding: '0',
    margin: '0',
    marginBottom: '2em',
    width: '100%',
    background: 'transparent',
    fontSize: '14.5px',
    color: 'var(--ide-fg)',
    caretColor: 'var(--ide-caret)',
    fontFamily: mono,
    outline: 'none' // Fix for outline showing up on some browsers
  }
}

export default terminalStyles
