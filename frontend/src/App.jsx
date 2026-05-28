import { useState } from 'react'

import Header from './components/Header'
import ScraperForm from './components/ScraperForm'
import Loader from './components/Loader'
import JobGrid from './components/JobGrid'
import EmptyState from './components/EmptyState'

import { runScraper } from './services/api'

export default function App() {

  const [jobs, setJobs] = useState([])

  const [loading, setLoading] = useState(false)

  const [error, setError] = useState('')

  const [stats, setStats] = useState({
    total: 0,
    companies: 0,
  })

  async function handleScrape(payload) {

    try {

      setLoading(true)
      setError('')
      setJobs([])

      const data = await runScraper(payload)

      console.log('SCRAPER RESPONSE:', data)

      const fetchedJobs = data.jobs || []

      setJobs(fetchedJobs)

      const uniqueCompanies = new Set(
        fetchedJobs.map(
          (job) => job.companyName
        )
      )

      setStats({
        total: fetchedJobs.length,
        companies: uniqueCompanies.size,
      })

    } catch (err) {

      console.error(err)

      setError(
        err.response?.data?.detail ||
        err.response?.data?.error ||
        err.message ||
        'Failed to run scraper'
      )

    } finally {

      setLoading(false)

    }
  }

  return (
    <div className="min-h-screen bg-slate-50 text-slate-950">

      <div className="max-w-7xl mx-auto px-6 py-8 space-y-8">

        {/* Header */}
        <Header />

        {/* Stats */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">

          <div className="bg-white border border-slate-200 rounded-xl p-6 hover:shadow-md transition-shadow">

            <p className="text-slate-500 text-xs uppercase tracking-wider font-semibold">
              Total Jobs
            </p>

            <h2 className="text-4xl font-bold mt-2 text-slate-900">
              {stats.total}
            </h2>

          </div>

          <div className="bg-white border border-slate-200 rounded-xl p-6 hover:shadow-md transition-shadow">

            <p className="text-slate-500 text-xs uppercase tracking-wider font-semibold">
              Companies
            </p>

            <h2 className="text-4xl font-bold mt-2 text-slate-900">
              {stats.companies}
            </h2>

          </div>

        </div>

        {/* Form */}
        <ScraperForm
          onSubmit={handleScrape}
          loading={loading}
        />

        {/* Loading */}
        {
          loading && (
            <div className="bg-white border border-slate-200 rounded-xl">
              <Loader />
            </div>
          )
        }

        {/* Error */}
        {
          error && (
            <div className="bg-red-50 border border-red-200 rounded-xl p-6">

              <h2 className="text-red-900 text-lg font-bold mb-2">
                Scraper Failed
              </h2>

              <p className="text-red-800">
                {error}
              </p>

            </div>
          )
        }

        {/* Results Header */}
        {
          jobs.length > 0 && !loading && (
            <div className="flex items-center justify-between pt-4">

              <div>

                <h2 className="text-2xl font-bold text-slate-900">
                  Scraped Jobs
                </h2>

                <p className="text-slate-500 mt-1 text-sm">
                  Live results from LinkedIn scraping
                </p>

              </div>

              <div className="bg-slate-100 border border-slate-300 text-slate-700 px-4 py-2 rounded-lg text-sm font-semibold">
                {jobs.length} Results
              </div>

            </div>
          )
        }

        {/* Empty State */}
        {
          !loading &&
          jobs.length === 0 &&
          !error && (
            <EmptyState />
          )
        }

        {/* Results */}
        {
          jobs.length > 0 && (
            <JobGrid jobs={jobs} />
          )
        }

      </div>
    </div>
  )
}