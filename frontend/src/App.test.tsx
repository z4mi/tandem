import { render, screen } from '@testing-library/react';
import { describe, it, expect } from 'vitest';
import App from './App';

describe('App Smoke Test', () => {
  it('renders without crashing and shows dashboard title', async () => {
    render(<App />);
    // Layout should be visible immediately
    expect(screen.getByText(/MCMC Compliance/i)).toBeTruthy();
    // Dashboard title should eventually appear after loading
    expect(await screen.findByText(/Compliance Dashboard/i)).toBeTruthy();
  });
});
