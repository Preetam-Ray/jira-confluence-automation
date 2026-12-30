import { Route, Routes } from 'react-router-dom';

export default function AppRoutes() {
  return (
    <Routes>
      <Route
        path="/"
        element={
          <main>
            <h1>Module 17 training scaffold</h1>
            <p>Neutral placeholder. No product features are implemented.</p>
          </main>
        }
      />
    </Routes>
  );
}
