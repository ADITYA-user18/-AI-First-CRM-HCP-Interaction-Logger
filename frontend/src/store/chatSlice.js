import { createSlice } from '@reduxjs/toolkit';

const chatSlice = createSlice({
  name: 'chat',
  initialState: {
    messages: [
      {
        id: 1,
        role: 'ai',
        content:
          "👋 Hello! I'm **PharmaAssist**, your AI CRM assistant.\n\nI can help you log HCP interactions directly from natural language — no manual form filling needed!\n\nTry saying:\n• *\"Today I met Dr. Smith, a Cardiologist, and discussed Product X. Sentiment was positive and I shared brochures.\"*\n• *\"Change the name to Dr. Johnson\"*\n• *\"Summarize this interaction\"*\n• *\"Suggest follow-up actions\"*",
        toolUsed: null,
        timestamp: new Date().toISOString(),
      },
    ],
    isLoading: false,
  },
  reducers: {
    addMessage(state, action) {
      state.messages.push({ id: Date.now(), ...action.payload });
    },
    setLoading(state, action) {
      state.isLoading = action.payload;
    },
    clearChat(state) {
      state.messages = state.messages.slice(0, 1); // keep greeting
    },
  },
});

export const { addMessage, setLoading, clearChat } = chatSlice.actions;
export default chatSlice.reducer;
