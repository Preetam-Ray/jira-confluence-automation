import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import App from '../src/App.jsx';

describe('scaffold route', () => {
  it('renders only the neutral training placeholder at the root route', () => {
    render(<App />);

    expect(
      screen.getByRole('heading', { name: 'Module 17 training scaffold' }),
    ).toBeTruthy();
    expect(
      screen.getByText('Neutral placeholder. No product features are implemented.'),
    ).toBeTruthy();
  });
});
