import React, { useState } from 'react';
import axios from 'axios';
import './index.css';

function App() {
  const [url, setUrl] = useState('');
  const [loading, setLoading] = useState(false);
  const [comments, setComments] = useState('');
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setComments('');
    setError('');

    try {
      const response = await axios.post('http://localhost:8000/api/review-pr', { url });
      if (response.data.comments) {
        setComments(response.data.comments);
      } else {
        setError(response.data.error || 'Unknown error occurred');
      }
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setUrl('');
    setComments('');
    setError('');
  };

  return (
    <div className="app">
      <h1>Bitbucket PR Reviewer</h1>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          placeholder="Enter Bitbucket PR URL"
          required
        />
        <div className="buttons">
          <button type="submit" disabled={loading}>Review</button>
          <button type="button" onClick={handleReset}>Reset</button>
        </div>
      </form>
      {loading && <p className="loading">Reviewing pull request...</p>}
      {comments && <div className="output"><h2>Review Comments:</h2><div className="scrollable"><pre>{comments}</pre></div></div>}
      {error && <p className="error">Error: {error}</p>}
    </div>
  );
}

export default App;