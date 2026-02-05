'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Card, CardContent, CardFooter, CardHeader, CardTitle } from '@/components/ui/card';
import { useAuth } from '@/components/providers/auth-provider';
import { validateEmail, validatePassword, validatePasswordMatch } from '@/lib/validators';

export function SignupForm() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [emailError, setEmailError] = useState('');
  const [passwordErrors, setPasswordErrors] = useState<string[]>([]);
  const [matchError, setMatchError] = useState('');
  const { register, loading, error, clearError } = useAuth();
  const router = useRouter();

  const validateInputs = (): boolean => {
    let isValid = true;

    // Validate email
    if (!validateEmail(email)) {
      setEmailError('Please enter a valid email address');
      isValid = false;
    } else {
      setEmailError('');
    }

    // Validate password
    const passwordValidation = validatePassword(password);
    if (!passwordValidation.isValid) {
      setPasswordErrors(passwordValidation.errors);
      isValid = false;
    } else {
      setPasswordErrors([]);
    }

    // Validate password match
    if (!validatePasswordMatch(password, confirmPassword)) {
      setMatchError('Passwords do not match');
      isValid = false;
    } else {
      setMatchError('');
    }

    return isValid;
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!validateInputs()) {
      return;
    }

    try {
      const success = await register({ email, password });

      if (success) {
        // Success is handled in the auth provider (redirects to dashboard)
        return;
      }
    } catch (err) {
      console.error('Signup error:', err);
    }
  };

  return (
    <Card className="w-full max-w-md mx-auto">
      <CardHeader>
        <CardTitle>Sign Up</CardTitle>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSubmit} className="space-y-4">
          <Input
            label="Email"
            type="email"
            value={email}
            onChange={(e) => {
              setEmail(e.target.value);
              if (emailError) setEmailError('');
              if (error) clearError(); // Clear error when user starts typing
            }}
            placeholder="Enter your email"
            error={emailError}
            required
          />
          <Input
            label="Password"
            type="password"
            value={password}
            onChange={(e) => {
              setPassword(e.target.value);
              if (passwordErrors.length > 0) setPasswordErrors([]);
              if (error) clearError(); // Clear error when user starts typing
            }}
            placeholder="Create a password"
            error={passwordErrors.length > 0 ? passwordErrors[0] : ''}
            required
          />
          {passwordErrors.length > 1 && (
            <div className="mt-1 space-y-1">
              {passwordErrors.slice(1).map((errMsg, idx) => (
                <p key={idx} className="text-xs text-destructive">{errMsg}</p>
              ))}
            </div>
          )}
          <Input
            label="Confirm Password"
            type="password"
            value={confirmPassword}
            onChange={(e) => {
              setConfirmPassword(e.target.value);
              if (matchError) setMatchError('');
              if (error) clearError(); // Clear error when user starts typing
            }}
            placeholder="Confirm your password"
            error={matchError}
            required
          />
          {error && (
            <div className="p-3 bg-destructive/10 border border-destructive/30 rounded-md mt-2">
              <p className="text-destructive text-sm">{error}</p>
            </div>
          )}
          <Button
            type="submit"
            className="w-full"
            disabled={loading}
          >
            {loading ? (
              <>
                <svg className="animate-spin -ml-1 mr-2 h-4 w-4 text-current" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                  <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                  <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg>
                Creating Account...
              </>
            ) : 'Create Account'}
          </Button>
        </form>
      </CardContent>
      <CardFooter className="flex flex-col">
        <p className="mt-4 text-sm text-muted-foreground">
          Already have an account? <a href="/login" className="underline">Log in</a>
        </p>
      </CardFooter>
    </Card>
  );
}