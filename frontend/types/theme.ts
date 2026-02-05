export type ThemeType = 'light' | 'dark' | 'system';

export interface ThemeSettings {
  mode: ThemeType;
  lastUpdated: Date;
  systemPreference: ThemeType;
  animationEnabled: boolean;
}

export interface ThemeContextType {
  theme: ThemeType;
  setTheme: (theme: ThemeType) => void;
  resolvedTheme: 'light' | 'dark';
}