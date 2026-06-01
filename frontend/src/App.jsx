import { useState } from "react";

import Header from "./components/Header";
import ScraperForm from "./components/ScraperForm";
import Loader from "./components/Loader";
import LeadTable from "./components/LeadTable";
import EmptyState from "./components/EmptyState";

import { runScraper } from "./services/api";

export default function App() {
  const [leads, setLeads] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const [stats, setStats] = useState({
    totalLeads: 0,
    companies: 0,
    pending: 0,
    remote: 0,
  });

  async function handleScrape(payload) {
    try {
      setLoading(true);
      setError("");
      setLeads([]);

      const response = await runScraper(payload);

      console.log("API RESPONSE:", response);

      const jobs = response.jobs || [];

      console.log("JOBS:", jobs);

      if (!response.success) {
        throw new Error(
          response.error || "Scraper failed"
        );
      }

      const fetchedLeads =
        response.jobs || [];

      setLeads(fetchedLeads);

      const uniqueCompanies = new Set(
        fetchedLeads.map(
          (lead) => lead.companyName
        )
      );

      const pendingCount =
        fetchedLeads.filter(
          (lead) =>
            lead.status ===
            "Pending Validation"
        ).length;

      const remoteCount =
        fetchedLeads.filter((lead) =>
          String(
            lead.workType || ""
          )
            .toLowerCase()
            .includes("remote")
        ).length;

      setStats({
        totalLeads:
          fetchedLeads.length,
        companies:
          uniqueCompanies.size,
        pending: pendingCount,
        remote: remoteCount,
      });
    } catch (err) {
      console.error(err);

      setError(
        err.response?.data?.error ||
          err.message ||
          "Failed to run scraper"
      );
    } finally {
      setLoading(false);
    }
  }
  console.log("LEADS STATE:", leads);

  return (
    <div className="min-h-screen bg-slate-50">
      <div className="max-w-7xl mx-auto px-8 py-8 space-y-8">

        <Header />

        {/* KPI Cards */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">

          <div className="bg-white border border-slate-200 rounded-xl p-6">
            <p className="text-xs uppercase tracking-wide text-slate-500 font-semibold">
              Raw Leads
            </p>

            <h2 className="text-4xl font-bold text-slate-900 mt-2">
              {stats.totalLeads}
            </h2>
          </div>

          <div className="bg-white border border-slate-200 rounded-xl p-6">
            <p className="text-xs uppercase tracking-wide text-slate-500 font-semibold">
              Companies
            </p>

            <h2 className="text-4xl font-bold text-slate-900 mt-2">
              {stats.companies}
            </h2>
          </div>

          <div className="bg-white border border-slate-200 rounded-xl p-6">
            <p className="text-xs uppercase tracking-wide text-slate-500 font-semibold">
              Pending Validation
            </p>

            <h2 className="text-4xl font-bold text-amber-600 mt-2">
              {stats.pending}
            </h2>
          </div>

          <div className="bg-white border border-slate-200 rounded-xl p-6">
            <p className="text-xs uppercase tracking-wide text-slate-500 font-semibold">
              Remote Roles
            </p>

            <h2 className="text-4xl font-bold text-blue-600 mt-2">
              {stats.remote}
            </h2>
          </div>

        </div>

        <ScraperForm
          onSubmit={handleScrape}
          loading={loading}
        />

        {loading && (
          <div className="bg-white border border-slate-200 rounded-xl">
            <Loader />
          </div>
        )}

        {error && (
          <div className="bg-red-50 border border-red-200 rounded-xl p-5">
            <h3 className="font-semibold text-red-900 mb-1">
              Scraper Error
            </h3>

            <p className="text-red-700 text-sm">
              {error}
            </p>
          </div>
        )}

        {!loading &&
          leads.length === 0 &&
          !error && (
            <EmptyState />
          )}

        {leads.length > 0 && (
          <>
            <div className="flex items-center justify-between">

              <div>
                <h2 className="text-2xl font-bold text-slate-900">
                  Raw Lead Queue
                </h2>

                <p className="text-sm text-slate-500 mt-1">
                  Leads awaiting V7 validation workflow
                </p>
              </div>

              <div className="px-4 py-2 bg-slate-100 border border-slate-200 rounded-lg text-sm font-medium text-slate-700">
                {leads.length} Leads
              </div>

            </div>

            <LeadTable leads={leads} />
          </>
        )}

      </div>
    </div>
  );
}