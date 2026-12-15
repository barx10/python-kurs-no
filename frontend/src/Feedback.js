import React from 'react';
import terms from "./terms.json"

export function InternalError({ranCode}) {
  const suggestions = [];
  if (ranCode) {
    suggestions.push(terms.try_running_code_again);
  }
  suggestions.push(terms.refresh_and_try_again, terms.try_using_different_browser);
  return <div>
    <p>{terms.internal_error_start.replace(/\$\{maybeErrorReported\}/, "").trim()}</p>
    <ul>
      {suggestions.map(suggestion => <li key={suggestion}>{suggestion}</li>)}
    </ul>
  </div>;
}

export class ErrorBoundary extends React.Component {
  state = {error: null};

  static getDerivedStateFromError(error) {
    return {error};
  }

  render() {
    const {error} = this.state;
    if (!error) {
      return this.props.children;
    }
    return <div style={{margin: "4em"}}>
      <div className="alert alert-danger" role="alert">
        <pre><code>{error.toString()}</code></pre>
      </div>
      <InternalError/>
    </div>;
  }
}
