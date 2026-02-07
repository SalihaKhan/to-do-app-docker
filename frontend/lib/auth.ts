// lib/auth.ts

/**
 * Checks if a JWT token is expired
 * @param token - The JWT token to check
 * @returns boolean indicating if the token is expired
 */
export const isTokenExpired = (token: string): boolean => {
  try {
    // Split the token to get the payload
    const tokenParts = token.split('.');
    
    if (tokenParts.length !== 3) {
      console.error('Invalid token format');
      return true; // Treat invalid tokens as expired
    }
    
    // Decode the payload (second part of the token)
    const tokenPayload = tokenParts[1];
    const decodedPayload = JSON.parse(atob(tokenPayload));
    
    // Get the current time in seconds since Unix epoch
    const currentTime = Math.floor(Date.now() / 1000);
    
    // Check if the token's expiration time has passed
    return decodedPayload.exp < currentTime;
  } catch (error) {
    console.error('Error decoding token:', error);
    return true; // Treat errors as expired tokens
  }
};

/**
 * Gets the expiration time from a JWT token
 * @param token - The JWT token
 * @returns Date object representing the expiration time, or null if invalid
 */
export const getTokenExpiration = (token: string): Date | null => {
  try {
    const tokenParts = token.split('.');
    
    if (tokenParts.length !== 3) {
      return null;
    }
    
    const tokenPayload = tokenParts[1];
    const decodedPayload = JSON.parse(atob(tokenPayload));
    
    // Convert the expiration timestamp to a Date object
    return new Date(decodedPayload.exp * 1000);
  } catch (error) {
    console.error('Error getting token expiration:', error);
    return null;
  }
};

/**
 * Checks if a JWT token is about to expire (within the next 5 minutes)
 * @param token - The JWT token to check
 * @returns boolean indicating if the token is about to expire
 */
export const isTokenAboutToExpire = (token: string): boolean => {
  try {
    const tokenParts = token.split('.');
    
    if (tokenParts.length !== 3) {
      return true; // Treat invalid tokens as expiring
    }
    
    const tokenPayload = tokenParts[1];
    const decodedPayload = JSON.parse(atob(tokenPayload));
    
    // Get the current time in seconds since Unix epoch
    const currentTime = Math.floor(Date.now() / 1000);
    
    // Check if the token will expire within the next 5 minutes (300 seconds)
    return decodedPayload.exp - currentTime < 300;
  } catch (error) {
    console.error('Error decoding token:', error);
    return true; // Treat errors as expiring tokens
  }
};