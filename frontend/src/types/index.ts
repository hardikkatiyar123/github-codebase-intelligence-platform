export interface FolderExplanation {
  path: string;
  description: string;
}

export interface AnalyzeRequest {
  repo_url: string;
}

export interface AnalyzeResponse {
  project_name: string;
  repo_id: string;
  tech_stack: string[];
  architecture_summary: string;
  entry_points: string[];
  folders: FolderExplanation[];
}

export interface ChatRequest {
  repo_id: string;
  question: string;
}

export interface ChatResponse {
  answer: string;
}
