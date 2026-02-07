'use client';

import { useState, useEffect, useCallback } from 'react';
import { useSearchParams, useRouter, usePathname } from 'next/navigation';
import { useDebounce } from '@/hooks/useDebounce';
import Input from '@/components/shared/Input';
import Button from '@/components/shared/Button';

interface TaskFiltersProps {
  onFilterChange: (filters: {
    status: 'all' | 'active' | 'completed' | 'high' | 'medium' | 'low';
    sort: 'created_desc' | 'created_asc' | 'title_asc' | 'title_desc';
    search: string;
  }) => void;
}

const TaskFilters: React.FC<TaskFiltersProps> = ({ onFilterChange }) => {
  const searchParams = useSearchParams();
  const router = useRouter();
  const pathname = usePathname();

  // Initialize state from URL params
  const initialStatus = (searchParams.get('status') as 'all' | 'active' | 'completed' | 'high' | 'medium' | 'low') || 'all';
  const initialSort = (searchParams.get('sort') as 'created_desc' | 'created_asc' | 'title_asc' | 'title_desc') || 'created_desc';
  const initialSearch = searchParams.get('search') || '';

  const [status, setStatus] = useState<'all' | 'active' | 'completed' | 'high' | 'medium' | 'low'>(initialStatus);
  const [sort, setSort] = useState<'created_desc' | 'created_asc' | 'title_asc' | 'title_desc'>(initialSort);
  const [search, setSearch] = useState(initialSearch);

  // Debounce the search input
  const debouncedSearch = useDebounce(search, 500);

  // Memoize the filter change handler to prevent recreation on each render
  const handleFilterChange = useCallback(() => {
    onFilterChange({ status, sort, search: debouncedSearch });
  }, [status, sort, debouncedSearch, onFilterChange]);

  // Update URL when filters change
  useEffect(() => {
    const params = new URLSearchParams(searchParams.toString());

    if (status !== 'all') {
      params.set('status', status);
    } else {
      params.delete('status');
    }

    if (sort !== 'created_desc') {
      params.set('sort', sort);
    } else {
      params.delete('sort');
    }

    if (debouncedSearch) {
      params.set('search', debouncedSearch);
    } else {
      params.delete('search');
    }

    // Only update URL if it actually changed
    const currentUrl = `${pathname}?${params.toString()}`;
    const currentPath = `${pathname}?${searchParams.toString()}`;

    if (currentUrl !== currentPath) {
      router.push(currentUrl, { scroll: false });
    }
  }, [status, sort, debouncedSearch, router, pathname, searchParams]);

  // Notify parent of filter changes
  useEffect(() => {
    handleFilterChange();
  }, [handleFilterChange]);

  return (
    <div className="flex flex-col lg:flex-row justify-between items-start gap-4 mb-6">
      <div className="flex flex-wrap gap-2 w-full lg:w-auto">
        <Button
          onClick={() => setStatus('all')}
          variant={status === 'all' ? 'primary' : 'outline'}
          size="sm"
        >
          All Tasks
        </Button>
        <Button
          onClick={() => setStatus('active')}
          variant={status === 'active' ? 'primary' : 'outline'}
          size="sm"
        >
          Active
        </Button>
        <Button
          onClick={() => setStatus('completed')}
          variant={status === 'completed' ? 'primary' : 'outline'}
          size="sm"
        >
          Completed
        </Button>
        <Button
          onClick={() => setStatus('high')}
          variant={status === 'high' ? 'primary' : 'outline'}
          size="sm"
        >
          High Priority
        </Button>
        <Button
          onClick={() => setStatus('medium')}
          variant={status === 'medium' ? 'primary' : 'outline'}
          size="sm"
        >
          Medium Priority
        </Button>
        <Button
          onClick={() => setStatus('low')}
          variant={status === 'low' ? 'primary' : 'outline'}
          size="sm"
        >
          Low Priority
        </Button>
      </div>

      <div className="flex flex-col sm:flex-row gap-4 w-full lg:w-auto">
        <div className="relative w-full sm:max-w-xs">
          <Input
            type="text"
            placeholder="Search tasks..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="w-full py-1.5"
          />
          {search && (
            <Button
              onClick={() => setSearch('')}
              variant="ghost"
              size="sm"
              className="absolute right-3 top-1/2 transform -translate-y-1/2 p-1 rounded-full"
              aria-label="Clear search"
            >
              <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
                <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
              </svg>
            </Button>
          )}
        </div>

        <select
          value={sort}
          onChange={(e) => setSort(e.target.value as any)}
          className="input w-full sm:w-auto py-1.5"
        >
          <option value="created_desc">Newest First</option>
          <option value="created_asc">Oldest First</option>
          <option value="title_asc">Title A-Z</option>
          <option value="title_desc">Title Z-A</option>
        </select>
      </div>
    </div>
  );
};

export default TaskFilters;