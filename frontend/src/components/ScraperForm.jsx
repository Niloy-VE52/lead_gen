
import { useState } from 'react'

export default function ScraperForm({
  onSubmit,
  loading,
}) {

  const [form, setForm] = useState({
    keywords: 'Customer Support Specialist',
    location: 'Australia',
    publishedAt: 'r86400',
    maxItems: 5,
    includeReviews: false,
    experienceLevel: [
      'entry-level',
      'associate',
    ],
    workType: [
      'remote',
    ],
  })

  function handleChange(event) {

    const {
      name,
      value,
      type,
      checked,
    } = event.target

    setForm((prev) => ({
      ...prev,
      [name]:
        type === 'checkbox'
          ? checked
          : value,
    }))
  }

  function handleMultiSelect(field, value) {

    setForm((prev) => {

      const exists = prev[field].includes(value)

      return {
        ...prev,

        [field]: exists
          ? prev[field].filter(
              (item) => item !== value
            )
          : [...prev[field], value],
      }
    })
  }

  function handleSubmit(event) {

    event.preventDefault()

    onSubmit({
      keywords: form.keywords
        .split(',')
        .map((item) => item.trim())
        .filter(Boolean),

      location: form.location,

      publishedAt: form.publishedAt,

      experienceLevel:
        form.experienceLevel,

      workType:
        form.workType,

      maxItems: Number(form.maxItems),

      includeReviews:
        form.includeReviews,
    })
  }

  return (
    <form
      onSubmit={handleSubmit}
      className="bg-white border border-slate-200 rounded-xl p-8"
    >

      <div className="flex items-center justify-between mb-8">

        <div>

          <h2 className="text-2xl font-bold text-slate-900">
            Configure Scraper
          </h2>

          <p className="text-slate-500 mt-2 text-sm">
            Set LinkedIn scraping filters
          </p>

        </div>

        <div className="hidden md:flex items-center gap-2 bg-slate-50 border border-slate-300 px-4 py-2 rounded-lg text-xs text-slate-600 font-medium">

          <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>

          Backend Connected

        </div>

      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">

        {/* Keywords */}
        <div className="space-y-2">

          <label className="text-sm font-semibold text-slate-700">
            Keywords
          </label>

          <input
            type="text"
            name="keywords"
            value={form.keywords}
            onChange={handleChange}
            placeholder="Customer Support Specialist"
            className="w-full bg-white border border-slate-300 rounded-lg px-4 py-3 outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-100 transition-all text-slate-900 text-sm"
          />

          <p className="text-xs text-slate-500">
            Separate multiple keywords with commas
          </p>

        </div>

        {/* Location */}
        <div className="space-y-2">

          <label className="text-sm font-semibold text-slate-700">
            Location
          </label>

          <input
            type="text"
            name="location"
            value={form.location}
            onChange={handleChange}
            placeholder="Australia"
            className="w-full bg-white border border-slate-300 rounded-lg px-4 py-3 outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-100 transition-all text-slate-900 text-sm"
          />

        </div>

        {/* Published */}
        <div className="space-y-2">

          <label className="text-sm font-semibold text-slate-700">
            Published Date
          </label>

          <select
            name="publishedAt"
            value={form.publishedAt}
            onChange={handleChange}
            className="w-full bg-white border border-slate-300 rounded-lg px-4 py-3 outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-100 transition-all text-slate-900 text-sm"
          >

            <option value="">
              Any Time
            </option>

            <option value="r86400">
              Last 24 Hours
            </option>

            <option value="r604800">
              Last 7 Days
            </option>

            <option value="r2592000">
              Last 30 Days
            </option>

          </select>

        </div>

        {/* Max Items */}
        <div className="space-y-2">

          <label className="text-sm font-semibold text-slate-700">
            Max Jobs
          </label>

          <input
            type="number"
            name="maxItems"
            min="1"
            max="100"
            value={form.maxItems}
            onChange={handleChange}
            className="w-full bg-white border border-slate-300 rounded-lg px-4 py-3 outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-100 transition-all text-slate-900 text-sm"
          />

        </div>

      </div>

      {/* Experience Levels */}
      <div className="mt-8">

        <h3 className="text-sm font-semibold text-slate-700 mb-4">
          Experience Level
        </h3>

        <div className="flex flex-wrap gap-2">

          {
            [
              'internship',
              'entry-level',
              'associate',
              'mid-senior',
              'director',
            ].map((level) => {

              const active =
                form.experienceLevel.includes(level)

              return (
                <button
                  key={level}
                  type="button"
                  onClick={() =>
                    handleMultiSelect(
                      'experienceLevel',
                      level
                    )
                  }
                  className={`
                    px-4 py-2 rounded-lg border transition-all text-sm font-medium

                    ${
                      active
                        ? 'bg-blue-50 border-blue-300 text-blue-700'
                        : 'bg-slate-50 border-slate-300 text-slate-700 hover:bg-slate-100'
                    }
                  `}
                >
                  {level}
                </button>
              )
            })
          }

        </div>

      </div>

      {/* Work Type */}
      <div className="mt-8">

        <h3 className="text-sm font-semibold text-slate-700 mb-4">
          Work Type
        </h3>

        <div className="flex flex-wrap gap-2">

          {
            [
              'remote',
              'hybrid',
              'on-site',
            ].map((type) => {

              const active =
                form.workType.includes(type)

              return (
                <button
                  key={type}
                  type="button"
                  onClick={() =>
                    handleMultiSelect(
                      'workType',
                      type
                    )
                  }
                  className={`
                    px-4 py-2 rounded-lg border transition-all text-sm font-medium

                    ${
                      active
                        ? 'bg-blue-50 border-blue-300 text-blue-700'
                        : 'bg-slate-50 border-slate-300 text-slate-700 hover:bg-slate-100'
                    }
                  `}
                >
                  {type}
                </button>
              )
            })
          }

        </div>

      </div>

      {/* Reviews Toggle */}
      <div className="mt-8 flex items-center justify-between bg-slate-50 border border-slate-200 rounded-lg p-4">

        <div>

          <h3 className="font-semibold text-slate-900 text-sm">
            Include Glassdoor Reviews
          </h3>

          <p className="text-xs text-slate-500 mt-1">
            Fetch company review summaries
          </p>

        </div>

        <label className="relative inline-flex items-center cursor-pointer">

          <input
            type="checkbox"
            name="includeReviews"
            checked={form.includeReviews}
            onChange={handleChange}
            className="sr-only peer"
          />

          <div className="w-12 h-7 bg-slate-300 rounded-full peer peer-checked:bg-blue-500 transition-all"></div>

          <div className="absolute left-0.5 top-0.5 w-6 h-6 bg-white rounded-full transition-all peer-checked:translate-x-5"></div>

        </label>

      </div>

      {/* Submit */}
      <button
        disabled={loading}
        className="w-full mt-10 bg-blue-600 text-white hover:bg-blue-700 active:bg-blue-800 transition-all rounded-lg py-3 text-sm font-semibold disabled:opacity-50 disabled:cursor-not-allowed"
      >

        {
          loading
            ? 'Running Scraper...'
            : 'Run Scraper'
        }

      </button>

    </form>
  )
}

