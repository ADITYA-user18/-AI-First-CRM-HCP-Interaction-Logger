import { useDispatch, useSelector } from 'react-redux';
import { setField } from '../store/interactionSlice';
import { FiSearch, FiBox } from 'react-icons/fi';

export default function InteractionForm() {
  const dispatch = useDispatch();
  const { formData } = useSelector((s) => s.interaction);

  const f = (field) => formData[field] ?? '';
  const isFilled = (val) => val !== '' && val !== null && val !== undefined;

  const handleChange = (field, value) => dispatch(setField({ field, value }));

  return (
    <div className="form-body">
      
      {/* Row 1: Name and Type */}
      <div className="row">
        <div className="col">
          <label className="label">HCP Name</label>
          <input
            className={`input-field ${isFilled(f('hcp_name')) ? 'filled' : ''}`}
            placeholder="Search or select HCP..."
            value={f('hcp_name')}
            onChange={(e) => handleChange('hcp_name', e.target.value)}
          />
        </div>
        <div className="col">
          <label className="label">Interaction Type</label>
          <select
            className={`input-field ${isFilled(f('interaction_type')) ? 'filled' : ''}`}
            value={f('interaction_type')}
            onChange={(e) => handleChange('interaction_type', e.target.value)}
          >
            <option value="in_person">Meeting</option>
            <option value="virtual">Virtual</option>
            <option value="phone_call">Phone Call</option>
            <option value="email">Email</option>
          </select>
        </div>
      </div>

      {/* Row 2: Date */}
      <div className="col">
        <label className="label">Date</label>
        <input
          type="date"
          className={`input-field ${isFilled(f('interaction_date')) ? 'filled' : ''}`}
          value={f('interaction_date')}
          onChange={(e) => handleChange('interaction_date', e.target.value)}
        />
      </div>

      {/* Row 4: Topics Discussed */}
      <div className="col">
        <label className="label">Topics Discussed</label>
        <textarea
          className={`input-field ${isFilled(f('notes')) ? 'filled' : ''}`}
          placeholder="Enter key discussion points..."
          value={f('notes')}
          onChange={(e) => handleChange('notes', e.target.value)}
        />
      </div>

      {/* Materials / Samples */}
      <div className="section-title">Materials Shared / Samples Distributed</div>
      <div className="materials-box">
        <div className="materials-header">
          <span>Materials Shared</span>
        </div>
        {formData.brochures_shared ? (
          <div style={{ fontSize: 13, color: '#10b981', fontWeight: 500 }}>✓ Brochures added</div>
        ) : (
          <div className="materials-empty">No materials added.</div>
        )}
      </div>
      <div className="materials-box">
        <div className="materials-header">
          <span>Samples Distributed</span>
        </div>
        {formData.samples_provided ? (
          <div style={{ fontSize: 13, color: '#10b981', fontWeight: 500 }}>✓ Samples provided</div>
        ) : (
          <div className="materials-empty">No samples added.</div>
        )}
      </div>

      {/* Sentiment */}
      <div className="col" style={{ marginTop: 8 }}>
        <label className="label" style={{ marginBottom: -2 }}>Observed/Inferred HCP Sentiment</label>
        <div className="sentiment-row">
          <label className="sentiment-radio">
            <input 
              type="radio" 
              name="sentiment" 
              checked={f('sentiment') === 'positive'}
              onChange={() => handleChange('sentiment', 'positive')} 
            /> 😊 Positive
          </label>
          <label className="sentiment-radio">
            <input 
              type="radio" 
              name="sentiment" 
              checked={f('sentiment') === 'neutral'}
              onChange={() => handleChange('sentiment', 'neutral')} 
            /> 😐 Neutral
          </label>
          <label className="sentiment-radio">
            <input 
              type="radio" 
              name="sentiment" 
              checked={f('sentiment') === 'negative'}
              onChange={() => handleChange('sentiment', 'negative')} 
            /> 😞 Negative
          </label>
        </div>
      </div>

      {/* Outcomes */}
      <div className="col">
        <label className="label">Outcomes</label>
        <textarea
          className={`input-field ${isFilled(f('summary')) ? 'filled' : ''}`}
          placeholder="Key outcomes or agreements..."
          value={f('summary')}
          onChange={(e) => handleChange('summary', e.target.value)}
        />
      </div>

      {/* Follow-up */}
      <div className="col">
        <label className="label">Follow-up Actions</label>
        <textarea
          className={`input-field ${isFilled(f('follow_up_notes')) ? 'filled' : ''}`}
          placeholder="Enter next steps or tasks..."
          value={f('follow_up_notes')}
          onChange={(e) => handleChange('follow_up_notes', e.target.value)}
          style={{ minHeight: '120px' }}
        />
      </div>
      
    </div>
  );
}
