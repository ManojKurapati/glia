import React, { useState } from 'react';
import axios from 'axios';
import { FileText, ShieldAlert, Sparkles, Activity, CheckCircle, AlertTriangle } from 'lucide-react';

const API_BASE = 'http://localhost:8080';

function App() {
  const [inputText, setInputText] = useState('');
  const [contextText, setContextText] = useState('General MSA');
  const [loading, setLoading] = useState(false);
  const [activeTab, setActiveTab] = useState('redline'); // 'redline' or 'extract'
  const [result, setResult] = useState(null);
  const [error, setError] = useState('');

  const handleReviewClause = async () => {
    if (!inputText) return;
    setLoading(true);
    setError('');
    setResult(null);
    try {
      const res = await axios.post(`${API_BASE}/review_clause`, {
        clause_text: inputText,
        context: contextText
      });
      setResult({ type: 'irac', data: res.data.data });
    } catch (err) {
      setError(err.message || 'Failed to connect to agent backend.');
    } finally {
      setLoading(false);
    }
  };

  const handleExtractEntities = async () => {
    if (!inputText) return;
    setLoading(true);
    setError('');
    setResult(null);
    try {
      const res = await axios.post(`${API_BASE}/extract_entities`, {
        document_text: inputText
      });
      setResult({ type: 'entities', data: res.data.data });
    } catch (err) {
      setError(err.message || 'Failed to connect to agent backend.');
    } finally {
      setLoading(false);
    }
  };

  const renderConfidence = (score) => {
    const numScore = parseFloat(score);
    if (isNaN(numScore)) return null;
    const isHigh = numScore >= 0.85;
    return (
      <div className={`confidence-badge ${isHigh ? 'confidence-high' : 'confidence-low'}`}>
        {isHigh ? <CheckCircle size={14} style={{ marginRight: '4px' }} /> : <AlertTriangle size={14} style={{ marginRight: '4px' }} />}
        Conf: {(numScore * 100).toFixed(1)}%
      </div>
    );
  };

  return (
    <div className="app-container">
      <header>
        <h1>GLIA Legal Intelligence</h1>
        <p className="subtitle">Autonomous Contract Analysis & Sovereign Processing</p>
      </header>

      <div className="dashboard-grid">
        {/* Input Column */}
        <div className="input-section glass-card">
          <h2><FileText size={24} color="#3b82f6" /> Document Input</h2>
          
          <div>
            <label style={{ display: 'block', marginBottom: '0.5rem', color: 'var(--text-muted)' }}>Context / Document Type</label>
            <input 
              type="text" 
              value={contextText} 
              onChange={(e) => setContextText(e.target.value)} 
              placeholder="e.g., Master Services Agreement"
            />
          </div>

          <div>
            <label style={{ display: 'block', marginBottom: '0.5rem', color: 'var(--text-muted)' }}>Clause or Document Text</label>
            <textarea 
              rows={12} 
              value={inputText}
              onChange={(e) => setInputText(e.target.value)}
              placeholder="Paste the legal clause or contract text here for agent analysis..."
            />
          </div>

          <div className="button-group">
            <button 
              onClick={() => { setActiveTab('redline'); handleReviewClause(); }}
              disabled={loading || !inputText}
              style={{ flex: 1 }}
            >
              {loading && activeTab === 'redline' ? <div className="loader"/> : <><Sparkles size={18} /> IRAC Review</>}
            </button>
            <button 
              onClick={() => { setActiveTab('extract'); handleExtractEntities(); }}
              disabled={loading || !inputText}
              style={{ flex: 1, backgroundColor: 'var(--bg-card)', border: '1px solid var(--accent-primary)' }}
            >
              {loading && activeTab === 'extract' ? <div className="loader"/> : <><Activity size={18} /> Extract Entities</>}
            </button>
          </div>
        </div>

        {/* Results Column */}
        <div className="results-section glass-card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
            <h2><ShieldAlert size={24} color="#10b981" /> Agent Analysis</h2>
            {result && result.type === 'irac' && renderConfidence(result.data.Confidence_Score)}
          </div>

          {!result && !loading && !error && (
            <div style={{ textAlign: 'center', color: 'var(--text-muted)', marginTop: '4rem' }}>
              <Activity size={48} style={{ opacity: 0.2, marginBottom: '1rem' }} />
              <p>Awaiting document input for AI processing.</p>
            </div>
          )}

          {error && (
            <div className="result-block" style={{ borderLeftColor: 'var(--accent-danger)' }}>
              <strong>Error Connecting to Agent API</strong>
              <p style={{ color: 'var(--accent-danger)' }}>{error}</p>
            </div>
          )}

          {result && result.type === 'irac' && (
            <div className="analysis-content">
               <div className="result-block">
                <strong>Issue</strong>
                <p>{result.data.Issue}</p>
              </div>
              <div className="result-block">
                <strong>Rule (From Playbook)</strong>
                <p>{result.data.Rule}</p>
              </div>
              <div className="result-block">
                <strong>Application</strong>
                <p>{result.data.Application}</p>
              </div>
              <div className="result-block">
                <strong>Conclusion</strong>
                <p>{result.data.Conclusion}</p>
              </div>
              <div className="result-block" style={{ borderLeftColor: '#8b5cf6', background: 'rgba(139, 92, 246, 0.05)' }}>
                <strong style={{ color: '#a78bfa' }}>Proposed Redline</strong>
                <p>{result.data.Proposed_Redline}</p>
              </div>
            </div>
          )}

          {result && result.type === 'entities' && (
            <div className="analysis-content">
              <div className="result-block">
                <strong>Jurisdiction</strong>
                <p>{result.data.Jurisdiction}</p>
              </div>
              
              <div className="result-block">
                <strong>Parties Identified</strong>
                <div style={{ marginTop: '0.5rem' }}>
                  {result.data.Parties?.length > 0 ? result.data.Parties.map((p, i) => (
                    <span key={i} className="entity-pill">{p}</span>
                  )) : <p>No parties extracted.</p>}
                </div>
              </div>

              <div className="result-block" style={{ borderLeftColor: '#f59e0b' }}>
                <strong style={{ color: '#fbbf24' }}>Critical Deadlines</strong>
                {result.data.Deadlines?.length > 0 ? (
                  <ul style={{ paddingLeft: '1.5rem', marginTop: '0.5rem' }}>
                    {result.data.Deadlines.map((d, i) => (
                      <li key={i} style={{ marginBottom: '0.5rem' }}>
                        <span style={{ color: '#fbbf24', fontWeight: 600 }}>{d.Date_or_Condition}:</span> {d.Description}
                      </li>
                    ))}
                  </ul>
                ) : <p>No deadlines calendared.</p>}
              </div>
            </div>
          )}

        </div>
      </div>
    </div>
  );
}

export default App;
