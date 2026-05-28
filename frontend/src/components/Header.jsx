
export default function Header() {
  return (
    <div className="border-b border-slate-200 -mx-6 px-6 py-6 mb-8">

      <div className="flex items-center justify-between">

        <div>

          <h1 className="text-3xl font-bold text-slate-950 tracking-tight">
            Lead Generation Dashboard
          </h1>

          <p className="text-slate-500 mt-2 text-sm max-w-2xl">
            Scrape LinkedIn jobs, calculate repeatability, enrich companies, and fetch Glassdoor reviews.
          </p>

        </div>

        <div className="flex items-center gap-2 bg-slate-50 border border-slate-200 px-4 py-2 rounded-lg text-xs text-slate-600 font-medium whitespace-nowrap">

          <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>

          API Connected

        </div>

      </div>

    </div>
  )
}