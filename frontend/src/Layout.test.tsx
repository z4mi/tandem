import { render, screen } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { describe, it, expect } from 'vitest';
import Layout from './components/Layout';

describe('Layout', () => {
  it('renders brand name', () => {
    render(
      <MemoryRouter>
        <Layout />
      </MemoryRouter>
    );
    expect(screen.getByText(/MCMC Compliance/i)).toBeTruthy();
  });

  it('renders navigation links', () => {
    render(
      <MemoryRouter>
        <Layout />
      </MemoryRouter>
    );
    expect(screen.getByText(/Dashboard/i)).toBeTruthy();
    expect(screen.getByText(/About/i)).toBeTruthy();
  });
});
