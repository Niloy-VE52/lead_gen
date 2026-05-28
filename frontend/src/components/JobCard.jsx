export default function JobCard({ job }) {

  return (
    <div className="group bg-white border border-slate-200 rounded-lg p-5 hover:shadow-md transition-all">

      <div className="flex justify-between items-start gap-4">

        <div className="flex-1 min-w-0">
          <h2 className="text-lg font-semibold text-slate-900 leading-tight">
            {job.jobTitle}
          </h2>

          <p className="text-slate-600 mt-1 text-sm">
            {job.companyName}
          </p>
        </div>

        <div className="flex-shrink-0 text-right">
          <div className="text-xs uppercase tracking-wider font-semibold text-slate-500 mb-1">
            Score
          </div>
          <div className="text-2xl font-bold text-slate-900">
            {job.Repeatability}
          </div>
        </div>

      </div>

      <div className="flex flex-wrap gap-2 mt-4">

        <span className="inline-flex items-center gap-1 bg-slate-100 px-3 py-1 rounded-lg text-xs font-medium text-slate-700">
          {job.location}
        </span>

        <span className="inline-flex items-center gap-1 bg-slate-100 px-3 py-1 rounded-lg text-xs font-medium text-slate-700">
          {job.workType}
        </span>

        <span className="inline-flex items-center gap-1 bg-slate-100 px-3 py-1 rounded-lg text-xs font-medium text-slate-700">
          {job.experienceLevel}
        </span>

      </div>

      <div className="mt-4 flex gap-2">
        <a
          href={job.jobUrl}
          target="_blank"
          className="flex-1 inline-flex items-center justify-center bg-blue-600 text-white font-medium px-4 py-2 rounded-lg hover:bg-blue-700 transition-colors text-sm"
        >
          Open Job
        </a>
      </div>

      {
        job.reviews && (
          <details className="mt-4 pt-4 border-t border-slate-200">

            <summary className="cursor-pointer text-sm font-semibold text-slate-900 hover:text-blue-600 transition-colors">
              Glassdoor Reviews
            </summary>

            <p className="text-sm text-slate-600 whitespace-pre-wrap leading-relaxed mt-3">
              {job.reviews}
            </p>

          </details>
        )
      }

    </div>
  )
}