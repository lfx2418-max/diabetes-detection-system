const ModelComparison = ({ modelVotes }) => {
  if (!modelVotes) return null;

  const models = [
    { name: 'Random Forest', key: 'random_forest', icon: '🌲' },
    { name: 'Logistic Regression', key: 'logistic_regression', icon: '📊' },
    { name: 'K-Nearest Neighbors', key: 'knn', icon: '🎯' },
    { name: 'Support Vector Machine', key: 'svm', icon: '⚡' },
  ];

  const getRiskColor = (risk) => {
    if (risk === 'Low') return '#10b981';
    if (risk === 'Medium') return '#f59e0b';
    if (risk === 'High') return '#ef4444';
    return '#6b7280';
  };

  const getRiskBadgeClass = (risk) => {
    if (risk === 'Low') return 'badge-low';
    if (risk === 'Medium') return 'badge-medium';
    if (risk === 'High') return 'badge-high';
    return 'badge-default';
  };

  // Calculate consensus
  const votes = Object.values(modelVotes);
  const voteCounts = votes.reduce((acc, vote) => {
    acc[vote] = (acc[vote] || 0) + 1;
    return acc;
  }, {});
  
  const consensus = Object.keys(voteCounts).reduce((a, b) => 
    voteCounts[a] > voteCounts[b] ? a : b
  );

  return (
    <div className="model-comparison">
      <h3>Multi-Model Analysis</h3>
      <p className="subtitle">Predictions from 4 different machine learning models</p>

      <div className="models-grid">
        {models.map((model) => {
          const prediction = modelVotes[model.key];
          return (
            <div key={model.key} className="model-card">
              <div className="model-icon">{model.icon}</div>
              <h4>{model.name}</h4>
              <div className={`risk-badge ${getRiskBadgeClass(prediction)}`}>
                {prediction} Risk
              </div>
            </div>
          );
        })}
      </div>

      <div className="consensus-section">
        <h4>Consensus Prediction</h4>
        <div className="consensus-result">
          <div 
            className={`consensus-badge ${getRiskBadgeClass(consensus)}`}
            style={{ borderColor: getRiskColor(consensus) }}
          >
            <span className="consensus-label">Majority Vote:</span>
            <span className="consensus-value">{consensus} Risk</span>
          </div>
          <p className="consensus-info">
            {voteCounts[consensus]} out of {votes.length} models agree
          </p>
        </div>
      </div>

      <div className="model-info">
        <details>
          <summary>About the Models</summary>
          <ul>
            <li><strong>Random Forest:</strong> Ensemble method using multiple decision trees for robust predictions</li>
            <li><strong>Logistic Regression:</strong> Statistical model analyzing probability of diabetes risk</li>
            <li><strong>K-Nearest Neighbors:</strong> Pattern matching based on similar patient profiles</li>
            <li><strong>Support Vector Machine:</strong> Advanced algorithm finding optimal decision boundaries</li>
          </ul>
        </details>
      </div>
    </div>
  );
};

export default ModelComparison;

