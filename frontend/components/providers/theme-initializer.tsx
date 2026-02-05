'use client';

import { useEffect } from 'react';

// This component handles theme initialization without causing hydration errors
export function ThemeInitializer() {
  useEffect(() => {
    // Initialize theme on the client side to prevent hydration mismatch
    const savedTheme = localStorage.getItem('theme');

    // Apply the theme class to the document element immediately
    const root = document.documentElement;

    // Determine the effective theme
    let effectiveTheme = 'dark'; // Default to dark as set in layout
    if (savedTheme === 'dark') {
      effectiveTheme = 'dark';
    } else if (savedTheme === 'light') {
      effectiveTheme = 'light';
    } else if (savedTheme === 'system') {
      // Use system preference if theme is 'system'
      effectiveTheme = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    }

    // Only update if different from the default
    if (!root.classList.contains(effectiveTheme)) {
      root.classList.remove('light', 'dark'); // Remove any existing theme classes
      root.classList.add(effectiveTheme);
    }
  }, []); // Empty dependency array to run only once after initial render

  // This component doesn't render anything visible, so it shouldn't cause hydration issues
  return null;
}