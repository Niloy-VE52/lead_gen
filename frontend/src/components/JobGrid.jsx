import JobCard from './JobCard'

export default function JobGrid({ jobs }) {

  return (
    <div className="grid grid-cols-1 gap-3">

      {
        jobs.map((job, index) => (
          <JobCard
            key={job.jobId || index}
            job={job}
          />
        ))
      }

    </div>
  )
}