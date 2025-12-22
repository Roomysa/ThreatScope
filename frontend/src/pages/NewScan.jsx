import { useState } from "react"

function NewScan() {
  const [scanning, setScanning] = useState(false)

  const modules = [
    "Username Enumeration",
    "Breach Lookup",
    "Social Profiles",
    "Metadata Extraction",
  ]

  return (
    <div className="space-y-8 max-w-3xl">
      <h1 className="text-2xl font-semibold text-zinc-100">
        New Scan
      </h1>

      {/* Target */}
      <div className="space-y-2">
        <label className="text-sm text-zinc-400">
          Target
        </label>
        <input
          disabled={scanning}
          placeholder="example@email.com"
          className="
            w-full bg-zinc-900 border border-zinc-800 rounded-md
            px-3 py-2 text-sm text-zinc-100
            disabled:opacity-50
          "
        />
      </div>

      {/* Modules */}
      <div className="space-y-3">
        <p className="text-sm text-zinc-400">
          Modules
        </p>

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
          {modules.map((m) => (
            <ModuleItem key={m} label={m} disabled={scanning} />
          ))}
        </div>
      </div>

      {/* Action */}
      {!scanning ? (
        <button
          onClick={() => setScanning(true)}
          className="
            bg-amber-500 text-zinc-950
            px-6 py-3 rounded-md
            text-sm font-semibold tracking-wide
            hover:bg-amber-400
          "
        >
          START SCAN
        </button>
      ) : (
        <ScanProgress modules={modules} />
      )}
    </div>
  )
}

function ModuleItem({ label, disabled }) {
  return (
    <label
      className="
        flex items-center gap-2
        bg-zinc-900 border border-zinc-800 rounded-md p-3
        text-sm text-zinc-200
      "
    >
      <input
        type="checkbox"
        disabled={disabled}
        className="accent-amber-500"
      />
      {label}
    </label>
  )
}

function ScanProgress({ modules }) {
  return (
    <div className="space-y-3 mt-4">
      <p className="text-sm text-amber-400">
        Scan in progress…
      </p>

      {modules.map((m, i) => (
        <div
          key={m}
          className="flex items-center justify-between
                     bg-zinc-900 border border-zinc-800
                     rounded-md px-3 py-2 text-sm"
        >
          <span>{m}</span>
          <span className="text-amber-400">Running</span>
        </div>
      ))}
    </div>
  )
}

export default NewScan
