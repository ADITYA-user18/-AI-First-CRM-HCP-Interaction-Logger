import { useEffect, useRef, useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { fillForm, editForm, setToolUsed } from '../store/interactionSlice';
import { addMessage, setLoading } from '../store/chatSlice';
import { sendChatMessage } from '../services/api';
import toast from 'react-hot-toast';
import ReactMarkdown from 'react-markdown';
import { FiSend } from 'react-icons/fi';

export default function ChatPanel() {
  const dispatch = useDispatch();
  const { messages, isLoading } = useSelector((s) => s.chat);
  const { formData } = useSelector((s) => s.interaction);
  const [input, setInput] = useState('');
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isLoading]);

  const handleSend = async () => {
    const msg = input.trim();
    if (!msg || isLoading) return;
    setInput('');

    dispatch(addMessage({ role: 'user', content: msg }));
    dispatch(setLoading(true));

    try {
      const resp = await sendChatMessage(msg, formData);
      const { message, form_data, tool_used, action } = resp.data;

      if (form_data && action === 'fill_form') {
        dispatch(fillForm(form_data));
        toast.success('Form populated successfully');
      } else if (form_data && action === 'edit_form') {
        dispatch(editForm(form_data));
        toast.success('Form updated successfully');
      }
      if (tool_used) dispatch(setToolUsed(tool_used));
      dispatch(addMessage({ role: 'ai', content: message }));
    } catch (err) {
      dispatch(addMessage({ role: 'ai', content: 'Could not connect to backend.' }));
    } finally {
      dispatch(setLoading(false));
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <>
      <div className="chat-body">
        {/* Intro bubble */}
        <div className="chat-message ai">
          <div className="chat-avatar ai">🤖</div>
          <div className="chat-bubble ai">
            <div className="markdown-body">
              Log interaction details here (e.g., "Met Dr. Smith, discussed Product X efficacy, positive sentiment, shared brochure") or ask for help.
            </div>
          </div>
        </div>
        
        {messages.filter(m => m.role !== 'ai' || m.content !== messages[0].content).map((msg, i) => (
          <div key={i} className={`chat-message ${msg.role}`}>
            <div className={`chat-avatar ${msg.role}`}>
              {msg.role === 'ai' ? '🤖' : '👤'}
            </div>
            <div className={`chat-bubble ${msg.role}`}>
              <div className="markdown-body">
                <ReactMarkdown>{msg.content}</ReactMarkdown>
              </div>
            </div>
          </div>
        ))}
        {isLoading && (
          <div className="chat-message ai">
            <div className="chat-avatar ai">🤖</div>
            <div className="chat-bubble ai">
              <div className="markdown-body">
                <em>Thinking...</em>
              </div>
            </div>
          </div>
        )}
        <div ref={bottomRef} />
      </div>

      <div className="chat-footer">
        <div className="chat-input-wrapper">
          <textarea
            className="chat-input"
            placeholder="Describe interaction..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            rows={1}
          />
          <button className="chat-btn" onClick={handleSend} disabled={isLoading || !input.trim()}>
            <span>A</span> Log
          </button>
        </div>
      </div>
    </>
  );
}
