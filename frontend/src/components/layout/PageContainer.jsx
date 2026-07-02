import React from 'react';

const PageContainer = ({ children }) => {
  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 w-full flex flex-col items-center justify-center min-h-[calc(100vh-8rem)]">
      {children}
    </div>
  );
};

export default PageContainer;
