function Sidebar() {
  return (
    <aside className="w-56 bg-zinc-900 text-zinc-100 p-5">
      <h3 className="text-lg font-semibold mb-6">ThreatScope</h3>
      <ul className="space-y-2 text-sm">
        <li className="hover:text-white cursor-pointer">Dashboard</li>
        <li className="hover:text-white cursor-pointer">New Scan</li>
        <li className="hover:text-white cursor-pointer">Results</li>
        <li className="hover:text-white cursor-pointer">Logs</li>
        <li className="hover:text-white cursor-pointer">Settings</li>
      </ul>
    </aside>
  )
}

export default Sidebar
