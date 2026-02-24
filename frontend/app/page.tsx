export default function DashboardPage() {
    return (
        <div className="min-h-screen bg-neutral-950 text-white font-sans selection:bg-indigo-500/30">
            {/* Navigation */}
            <nav className="border-b border-neutral-800 bg-neutral-900/50 backdrop-blur-md sticky top-0 z-50">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
                    <div className="flex items-center gap-2">
                        <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center">
                            <span className="font-bold text-white tracking-widest text-sm">GR</span>
                        </div>
                        <span className="font-bold text-lg tracking-tight">Genie Rank Ai</span>
                    </div>
                    <div className="flex gap-6 text-sm font-medium text-neutral-400">
                        <a href="#" className="text-white">Dashboard</a>
                        <a href="#" className="hover:text-white transition-colors">Agents</a>
                        <a href="#" className="hover:text-white transition-colors">Campaigns</a>
                        <a href="#" className="hover:text-white transition-colors">Settings</a>
                    </div>
                </div>
            </nav>

            {/* Main Content */}
            <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">

                {/* Header */}
                <header>
                    <h1 className="text-3xl font-semibold tracking-tight">Global Mastery Overview</h1>
                    <p className="text-neutral-400 mt-2">Monitoring 142 domains across 6 active agency tenants.</p>
                </header>

                {/* Master Scores Grid */}
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                    <ScoreCard title="Avg. SEO Score" score={72} trend="+4.2%" trendUp />
                    <ScoreCard title="Avg. AIO Score" score={64} trend="+1.1%" trendUp />
                    <ScoreCard title="Avg. GEO Score" score={81} trend="-0.8%" trendUp={false} />
                    <ScoreCard title="Avg. AEO Score" score={59} trend="+8.4%" trendUp />
                </div>

                {/* Action Priority Queue */}
                <section className="bg-neutral-900 border border-neutral-800 rounded-xl p-6">
                    <div className="flex justify-between items-center mb-6">
                        <h2 className="text-xl font-medium tracking-tight">Master Orchestrator Queue</h2>
                        <button className="text-sm bg-white text-black px-4 py-2 rounded-md font-medium hover:bg-neutral-200 transition-colors">
                            Approve All Safely
                        </button>
                    </div>
                    <div className="space-y-4">
                        <TaskRow
                            site="tech-startup.io"
                            task="Rewrite H1 & Inject FAQ Schema (Snippet Gap > 50%)"
                            confidence="96%"
                            roi="High"
                        />
                        <TaskRow
                            site="local-attorney.com"
                            task="Acquire 3 DR50+ exact match anchor links (Authority Gap)"
                            confidence="82%"
                            roi="Medium"
                        />
                        <TaskRow
                            site="ecommerce-demo.store"
                            task="Expand Top 10 product descriptions by 500 words (Content Gap)"
                            confidence="88%"
                            roi="High"
                        />
                    </div>
                </section>

            </main>
        </div>
    );
}

function ScoreCard({ title, score, trend, trendUp }: { title: string, score: number, trend: string, trendUp: boolean }) {
    return (
        <div className="bg-neutral-900 border border-neutral-800 p-5 rounded-xl flex flex-col justify-between h-32 hover:border-neutral-700 transition-colors">
            <div className="text-sm text-neutral-400 font-medium">{title}</div>
            <div className="flex items-end justify-between">
                <div className="text-4xl font-semibold">{score}</div>
                <div className={`text-sm font-medium ${trendUp ? 'text-emerald-400' : 'text-rose-400'}`}>
                    {trend}
                </div>
            </div>
        </div>
    );
}

function TaskRow({ site, task, confidence, roi }: { site: string, task: string, confidence: string, roi: string }) {
    return (
        <div className="flex items-center justify-between p-4 bg-neutral-950 rounded-lg border border-neutral-800/50 hover:bg-neutral-800/20 transition-colors">
            <div className="flex-1">
                <div className="text-sm font-mono text-indigo-400 mb-1">{site}</div>
                <div className="text-sm font-medium">{task}</div>
            </div>
            <div className="flex items-center gap-6">
                <div className="text-right">
                    <div className="text-xs text-neutral-500 uppercase tracking-widest">Confidence</div>
                    <div className="text-sm font-medium text-emerald-400">{confidence}</div>
                </div>
                <div className="text-right">
                    <div className="text-xs text-neutral-500 uppercase tracking-widest">Est. ROI</div>
                    <div className="text-sm font-medium">{roi}</div>
                </div>
                <button className="bg-indigo-500/10 text-indigo-400 hover:bg-indigo-500/20 px-3 py-1.5 rounded text-sm font-medium transition-colors border border-indigo-500/20">
                    Review Patch
                </button>
            </div>
        </div>
    );
}
