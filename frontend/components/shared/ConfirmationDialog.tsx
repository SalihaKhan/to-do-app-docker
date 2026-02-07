'use client';

import React, { useEffect, useRef } from 'react';
import Button from './Button';

interface ConfirmationDialogProps {
  isOpen: boolean;
  title: string;
  message: string;
  confirmText: string;
  cancelText: string;
  onConfirm: () => void;
  onCancel: () => void;
  confirmButtonType?: 'primary' | 'secondary' | 'danger' | 'accent';
}

const ConfirmationDialog: React.FC<ConfirmationDialogProps> = ({
  isOpen,
  title,
  message,
  confirmText,
  cancelText,
  onConfirm,
  onCancel,
  confirmButtonType = 'danger'
}) => {
  const dialogRef = useRef<HTMLDivElement>(null);
  const cancelBtnRef = useRef<HTMLButtonElement>(null);

  // Focus management: Focus the cancel button when dialog opens
  useEffect(() => {
    if (isOpen && cancelBtnRef.current) {
      cancelBtnRef.current.focus();
    }
  }, [isOpen]);

  // Trap focus inside the dialog when it's open
  useEffect(() => {
    if (!isOpen) return;

    const focusableElements = dialogRef.current?.querySelectorAll(
      'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'
    ) as NodeListOf<HTMLElement>;

    if (!focusableElements || focusableElements.length === 0) return;

    const firstElement = focusableElements[0];
    const lastElement = focusableElements[focusableElements.length - 1];

    const handleTab = (e: KeyboardEvent) => {
      if (e.key !== 'Tab') return;

      if (e.shiftKey) {
        // Shift + Tab: go backwards
        if (document.activeElement === firstElement) {
          lastElement.focus();
          e.preventDefault();
        }
      } else {
        // Tab: go forwards
        if (document.activeElement === lastElement) {
          firstElement.focus();
          e.preventDefault();
        }
      }
    };

    document.addEventListener('keydown', handleTab);

    return () => {
      document.removeEventListener('keydown', handleTab);
    };
  }, [isOpen]);

  if (!isOpen) return null;

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black bg-opacity-50 backdrop-blur-sm"
      aria-hidden={!isOpen}
      onClick={onCancel} // Close dialog when clicking outside
    >
      <div
        ref={dialogRef}
        className="card w-full max-w-md p-6 shadow-xl"
        role="dialog"
        aria-modal="true"
        aria-labelledby="confirmation-dialog-title"
        aria-describedby="confirmation-dialog-message"
        tabIndex={-1} // Make the dialog focusable
        onClick={(e) => e.stopPropagation()} // Prevent closing when clicking inside dialog
      >
        <div className="text-center">
          <h3
            id="confirmation-dialog-title"
            className="text-lg font-semibold text-slate-100 mb-2"
          >
            {title}
          </h3>
          <p
            id="confirmation-dialog-message"
            className="text-slate-300 mb-6"
          >
            {message}
          </p>

          <div className="flex justify-center gap-3">
            <Button
              ref={cancelBtnRef}
              onClick={onCancel}
              variant="outline"
            >
              {cancelText}
            </Button>
            <Button
              onClick={onConfirm}
              variant={confirmButtonType === 'danger' ? 'danger' : confirmButtonType === 'primary' ? 'primary' : confirmButtonType === 'secondary' ? 'outline' : 'primary'}
            >
              {confirmText}
            </Button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ConfirmationDialog;