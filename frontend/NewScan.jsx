function NewScan() {
  return (
    <div className="space-y-8 max-w-3xl">
      <h1 className="text-2xl font-semibold text-zinc-100">
        New Scan
      </h1>

      {/* Target Input */}
      <div className="space-y-2">
        <label className="text-sm text-zinc-400">
          Target
        </label>
        <input
          type="text"
          placeholder="email · username · domain · IP"
          className="w-full bg-zinc-900 border border-zinc-800 rounded-md px-3 py-2 text-sm text-zinc-100
                     placeholder-zinc-500 focus:outline-none focus:ring-1 focus:ring-emerald-400
                     focus:border-emerald-400"
        />
      </div>

      {/* Modules */}
      <div className="space-y-3">
        <p className="text-sm text-zinc-400">
          Modules
        </p>

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <ModuleItem label="Username Enumeration" />
          <ModuleItem label="Breach Lookup" />
          <ModuleItem label="Social Profiles" />
          <ModuleItem label="Metadata Extraction" />
        </div>
      </div>

      {/* Action */}
      <button
        className="bg-emerald-400 text-zinc-950 px-5 py-2 rounded-md text-sm font-medium
                   hover:bg-emerald-300 transition-colors"
      >
        Start Scan
      </button>
    </div>
  )
}

function ModuleItem({ label }) {
  return (
    <label
      className="flex items-center gap-2 bg-zinc-900 border border-zinc-800 rounded-md p-3
                 text-sm text-zinc-200 cursor-pointer
                 hover:border-emerald-400/50 transition-colors"
    >
      <input
        type="checkbox"
        className="accent-emerald-400"
      />
      {label}
    </label>
  )
}

export default NewScan

