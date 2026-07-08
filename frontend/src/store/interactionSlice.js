import { createSlice } from '@reduxjs/toolkit';

const initialFormData = {
  hcp_name: '',
  hcp_specialty: '',
  interaction_date: '',
  interaction_type: 'in_person',
  location: '',
  products_discussed: '',
  sentiment: 'neutral',
  notes: '',
  summary: '',
  brochures_shared: false,
  samples_provided: false,
  follow_up_required: false,
  follow_up_date: '',
  follow_up_notes: '',
};

const interactionSlice = createSlice({
  name: 'interaction',
  initialState: {
    formData: { ...initialFormData },
    savedId: null,
    isSaved: false,
    lastToolUsed: null,
    lastAction: null,
  },
  reducers: {
    fillForm(state, action) {
      // Replace entire form (log_interaction)
      const data = action.payload;
      Object.keys(initialFormData).forEach((key) => {
        if (data[key] !== undefined && data[key] !== null && data[key] !== '') {
          state.formData[key] = data[key];
        }
      });
      state.isSaved = false;
      state.lastAction = 'fill_form';
    },
    editForm(state, action) {
      // Merge only changed fields (edit_interaction / others)
      const changes = action.payload;
      Object.keys(changes).forEach((key) => {
        if (changes[key] !== undefined && changes[key] !== null) {
          state.formData[key] = changes[key];
        }
      });
      state.isSaved = false;
      state.lastAction = 'edit_form';
    },
    setField(state, action) {
      const { field, value } = action.payload;
      state.formData[field] = value;
      state.isSaved = false;
    },
    resetForm(state) {
      state.formData = { ...initialFormData };
      state.savedId = null;
      state.isSaved = false;
      state.lastToolUsed = null;
      state.lastAction = null;
    },
    markSaved(state, action) {
      state.isSaved = true;
      state.savedId = action.payload;
    },
    setToolUsed(state, action) {
      state.lastToolUsed = action.payload;
    },
  },
});

export const { fillForm, editForm, setField, resetForm, markSaved, setToolUsed } =
  interactionSlice.actions;

export default interactionSlice.reducer;
