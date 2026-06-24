'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { ArrowLeft, Box, LayoutTemplate, Layers, FolderTree } from 'lucide-react';
import { AnalyzeResponse } from '@/types';
import ChatPanel from '@/components/ChatPanel';

export default function AnalysisPage() {
  const [data, setData] = useState<AnalyzeResponse | null>(null);
  const router = useRouter();

  useEffect(() => {
    const stored = sessionStorage.getItem('analysisResult');
    if (!stored) {
      router.push('/');
      return;
    }
    setData(JSON.parse(stored));
  }, [router]);

  if (!data) return null;

  return (
    <div className="min-h-screen bg-slate-50 dark:bg-slate-950 p-4 md:p-8">
      <div className="max-w-7xl mx-auto space-y-6">
        <button 
          onClick={() => router.push('/')}
          className="flex items-center gap-2 text-slate-600 dark:text-slate-400 hover:text-primary transition-colors"
        >
          <ArrowLeft size={20} />
          <span>Back to Search</span>
        </button>

        <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 bg-white dark:bg-slate-900 p-6 rounded-2xl shadow-sm border border-slate-200 dark:border-slate-800">
          <div>
            <h1 className="text-3xl font-bold text-slate-900 dark:text-white flex items-center gap-3">
              <Box className="text-primary" />
              {data.project_name}
            </h1>
          </div>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <div className="lg:col-span-2 space-y-6">
            <div className="bg-white dark:bg-slate-900 p-6 rounded-2xl shadow-sm border border-slate-200 dark:border-slate-800">
              <h2 className="text-xl font-semibold mb-4 flex items-center gap-2 text-slate-800 dark:text-slate-200">
                <LayoutTemplate className="w-5 h-5 text-primary" />
                Architecture Summary
              </h2>
              <div className="prose dark:prose-invert max-w-none text-slate-600 dark:text-slate-400">
                <p>{data.architecture_summary}</p>
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="bg-white dark:bg-slate-900 p-6 rounded-2xl shadow-sm border border-slate-200 dark:border-slate-800">
                <h2 className="text-lg font-semibold mb-4 flex items-center gap-2 text-slate-800 dark:text-slate-200">
                  <Layers className="w-5 h-5 text-primary" />
                  Tech Stack
                </h2>
                <div className="flex flex-wrap gap-2">
                  {data.tech_stack.map((tech) => (
                    <span key={tech} className="px-3 py-1 bg-blue-50 dark:bg-blue-900/30 text-blue-700 dark:text-blue-300 rounded-full text-sm font-medium border border-blue-100 dark:border-blue-800/50">
                      {tech}
                    </span>
                  ))}
                </div>
              </div>

              <div className="bg-white dark:bg-slate-900 p-6 rounded-2xl shadow-sm border border-slate-200 dark:border-slate-800">
                <h2 className="text-lg font-semibold mb-4 flex items-center gap-2 text-slate-800 dark:text-slate-200">
                  <Box className="w-5 h-5 text-primary" />
                  Entry Points
                </h2>
                <ul className="space-y-2">
                  {data.entry_points.length > 0 ? data.entry_points.map((ep) => (
                    <li key={ep} className="text-sm text-slate-600 dark:text-slate-400 bg-slate-50 dark:bg-slate-800/50 p-2 rounded-lg font-mono">
                      {ep}
                    </li>
                  )) : (
                    <li className="text-sm text-slate-500">No standard entry points detected.</li>
                  )}
                </ul>
              </div>
            </div>

            <div className="bg-white dark:bg-slate-900 p-6 rounded-2xl shadow-sm border border-slate-200 dark:border-slate-800">
              <h2 className="text-lg font-semibold mb-4 flex items-center gap-2 text-slate-800 dark:text-slate-200">
                <FolderTree className="w-5 h-5 text-primary" />
                Folder Structure
              </h2>
              <div className="space-y-4">
                {data.folders.map((folder) => (
                  <div key={folder.path} className="border-l-2 border-primary/30 pl-4 py-1">
                    <h3 className="font-mono font-semibold text-slate-800 dark:text-slate-200">{folder.path}/</h3>
                    <p className="text-sm text-slate-600 dark:text-slate-400 mt-1">{folder.description}</p>
                  </div>
                ))}
                {data.folders.length === 0 && (
                  <p className="text-sm text-slate-500">No root folders found or analyzed.</p>
                )}
              </div>
            </div>
          </div>

          <div className="lg:col-span-1">
            <div className="sticky top-6">
              <ChatPanel repoId={data.repo_id} />
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
