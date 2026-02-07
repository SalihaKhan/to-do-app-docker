import { Suspense } from "react";
import TaskListContent from './TaskListContent';

const TaskListPage = () => {
  return (
    <Suspense fallback={<div className="min-h-[calc(100vh-128px)] flex items-center justify-center">Loading tasks...</div>}>
      <TaskListContent />
    </Suspense>
  );
};

export default TaskListPage;