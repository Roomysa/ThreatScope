import Sidebar from "./Sidebar"
import Topbar from "./Topbar"

function Layout({ children }) {
  return (
    <div className="flex h-screen bg-zinc-950">
      <Sidebar />

      <div className="flex flex-col flex-1">
        <Topbar />
        <main className="flex-1 bg-zinc-950 text-zinc-100 p-6 overflow-auto">
          {children}
        </main>
      </div>
    </div>
  )
}

export default Layout
