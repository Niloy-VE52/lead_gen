export default function LeadTable({ leads }) {

  function getDecisionStyle(job) {

    if (job.priority === 'HIGH') {
      return 'bg-green-100 text-green-800'
    }

    if (job.priority === 'MEDIUM') {
      return 'bg-blue-100 text-blue-800'
    }

    if (job.decision === 'HOLD') {
      return 'bg-amber-100 text-amber-800'
    }

    return 'bg-red-100 text-red-800'
  }

  return (

    <div className="bg-white border border-slate-200 rounded-xl overflow-hidden shadow-sm">

      <div className="overflow-x-auto">

        <table className="w-full">

          <thead>

            <tr className="bg-slate-100 border-b border-slate-200">

              <th className="text-left px-5 py-4 text-xs font-bold uppercase tracking-wider text-slate-600">
                Company
              </th>

              <th className="text-left px-5 py-4 text-xs font-bold uppercase tracking-wider text-slate-600">
                Role
              </th>

              <th className="text-left px-5 py-4 text-xs font-bold uppercase tracking-wider text-slate-600">
                Location
              </th>

              <th className="text-left px-5 py-4 text-xs font-bold uppercase tracking-wider text-slate-600">
                Repeatability
              </th>

              <th className="text-left px-5 py-4 text-xs font-bold uppercase tracking-wider text-slate-600">
                Score
              </th>

              <th className="text-left px-5 py-4 text-xs font-bold uppercase tracking-wider text-slate-600">
                Decision
              </th>

              <th className="text-left px-5 py-4 text-xs font-bold uppercase tracking-wider text-slate-600">
                Job
              </th>

            </tr>

          </thead>

          <tbody>

            {
              (leads || []).map((job, index) => (

                <tr
                  key={job.jobId || index}
                  className="border-b border-slate-100 hover:bg-slate-50 transition-colors"
                >

                  <td className="px-5 py-4">

                    <div className="font-semibold text-slate-900">
                      {job.companyName}
                    </div>

                  </td>

                  <td className="px-5 py-4">

                    <div className="font-medium text-slate-800">
                      {job.jobTitle}
                    </div>

                  </td>

                  <td className="px-5 py-4 text-slate-600">
                    {job.location || '-'}
                  </td>

                  <td className="px-5 py-4">

                    <span className="font-bold text-slate-900">
                      {job.Repeatability || 0}
                    </span>

                  </td>

                  <td className="px-5 py-4">

                    <span className="font-bold text-slate-900">
                      {job.score ?? '-'}
                    </span>

                  </td>

                  <td className="px-5 py-4">

                    <span
                      className={`
                        inline-flex
                        px-3
                        py-1
                        rounded-full
                        text-xs
                        font-semibold
                        ${getDecisionStyle(job)}
                      `}
                    >
                      {job.priority || job.decision || 'Pending'}
                    </span>

                  </td>

                  <td className="px-5 py-4">

                    <a
                      href={job.jobUrl}
                      target="_blank"
                      rel="noreferrer"
                      className="text-blue-600 hover:text-blue-800 font-medium"
                    >
                      Open
                    </a>

                  </td>

                </tr>

              ))
            }

          </tbody>

        </table>

      </div>

    </div>
  )
}