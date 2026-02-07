import { useState } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import Input from '@/components/shared/Input';
import Button from '@/components/shared/Button';
import { useAuth } from '@/contexts/AuthContext';
import { authAPI } from '@/lib/api';

interface SignupFormProps {
  onSuccess?: () => void;
}

const SignupForm: React.FC<SignupFormProps> = ({ onSuccess }) => {
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [error, setError] = useState('');
  const router = useRouter();

  const { login } = useAuth();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    // Client-side validation
    if (!name || !email || !password || !confirmPassword) {
      setError('All fields are required');
      return;
    }

    if (!/^\S+@\S+\.\S+$/.test(email)) {
      setError('Please enter a valid email address');
      return;
    }

    if (password.length < 8) {
      setError('Password must be at least 8 characters');
      return;
    }

    // Check for at least one uppercase, one lowercase, and one number
    const hasUpperCase = /[A-Z]/.test(password);
    const hasLowerCase = /[a-z]/.test(password);
    const hasNumber = /[0-9]/.test(password);

    if (!hasUpperCase || !hasLowerCase || !hasNumber) {
      setError('Password must contain at least one uppercase letter, one lowercase letter, and one number');
      return;
    }

    if (password !== confirmPassword) {
      setError('Passwords do not match');
      return;
    }

    try {
      // Use the authAPI utility instead of direct fetch
      const data = await authAPI.signup(email, password, name);

      // Store JWT token in localStorage and update auth context
      const tokenPayload = data.access_token.split('.')[1];
      const decodedPayload = JSON.parse(atob(tokenPayload));
      const userInfo = {
        id: decodedPayload.sub,
        email: email, // Use the email from the form
        name: name, // Use the name from the form
      };

      login({...userInfo, token: data.access_token});

      // Call success callback if provided
      if (onSuccess) {
        onSuccess();
      } else {
        // Redirect to tasks page
        router.push('/tasks');
        router.refresh();
      }
    } catch (err: any) {
      setError(err.message || 'An error occurred during signup');
      console.error(err);
    }
  };

  return (
    <div className="card p-8">
      <div className="text-center mb-8">
        <div className="mx-auto h-16 w-16 rounded-full bg-slate-800 flex items-center justify-center mb-4">
          <svg xmlns="http://www.w3.org/2000/svg" className="h-8 w-8 text-indigo-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M18 9v3m0 0v3m0-3h3m-3 0h-3m-2-5a4 4 0 11-8 0 4 4 0 018 0zM3 20a6 6 0 0112 0v1H3v-1z" />
          </svg>
        </div>
        <h2 className="heading-secondary">Create your account</h2>
        <p className="mt-2 text-body">Join us today! Please enter your details</p>
      </div>

      <form className="mt-8 space-y-6" onSubmit={handleSubmit}>
        {error && (
          <div className="card p-4">
            <div className="text-sm text-error">{error}</div>
          </div>
        )}
        <Input
          label="Full Name"
          type="text"
          value={name}
          onChange={(e) => setName(e.target.value)}
          required
          placeholder="Enter your full name"
        />
        <Input
          label="Email address"
          type="email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          required
          placeholder="Enter your email"
        />
        <Input
          label="Password"
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
          placeholder="Enter your password"
        />
        <Input
          label="Confirm Password"
          type="password"
          value={confirmPassword}
          onChange={(e) => setConfirmPassword(e.target.value)}
          required
          placeholder="Confirm your password"
        />
        <div>
          <Button type="submit" variant="primary" className="w-full py-3">
            Sign up
          </Button>
        </div>
      </form>

      <div className="mt-6 text-center">
        <p className="text-sm text-body">
          Already have an account?{' '}
          <Link href="/auth/login" className="font-medium text-indigo-400 hover:text-indigo-300 transition-colors">
            Sign in
          </Link>
        </p>
      </div>
    </div>
  );
};

export default SignupForm;