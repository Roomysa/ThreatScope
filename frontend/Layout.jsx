import Sidebar from "./Sidebar"
import Topbar from "./Topbar"

function Layout({ children }) {
  return (
    <div className="flex h-screen bg-zinc-950">
      <Sidebar />
      <div className="flex flex-col flex-1">
        <Topbar />
        <main className="p-6 text-zinc-100 flex-1 overflow-auto">
          {children}
        </main>
      </div>
    </div>
  )
}

export default Layout
