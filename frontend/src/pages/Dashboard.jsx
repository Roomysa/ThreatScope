function Dashboard() {
  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-semibold">Dashboard</h1>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <MetricCard title="Total Scans" value="124" />
        <MetricCard title="Active Scans" value="3" />
        <MetricCard title="High-Risk Findings" value="17" />
        <MetricCard title="Failed Modules" value="2" />
      </div>
    </div>
  )
}

function MetricCard({ title, value }) {
  return (
    <div className="bg-zinc-900 border border-zinc-800 rounded-lg p-4">
      <p className="text-sm text-zinc-400">{title}</p>
      <p className="text-2xl font-semibold mt-1">{value}</p>
    </div>
  )
}

export default Dashboard
