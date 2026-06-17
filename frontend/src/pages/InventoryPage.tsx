import { Minus, Plus, RefreshCw, Search, Save } from "lucide-react";
import { useEffect, useState } from "react";

import { api } from "../services/api";
import type { Product } from "../types/api";

export function InventoryPage() {
  const [products, setProducts] = useState<Product[]>([]);
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  async function loadProducts(value = search) {
    setLoading(true);
    setError("");
    try {
      setProducts(await api.products(value));
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unable to load products.");
    } finally {
      setLoading(false);
    }
  }

  async function update(id: number, payload: { stock?: number; threshold?: number }) {
    const updated = await api.updateProduct(id, payload);
    setProducts((current) => current.map((product) => (product.id === id ? updated : product)));
  }

  useEffect(() => {
    void loadProducts("");
  }, []);

  return (
    <div className="space-y-5">
      <div className="flex flex-col justify-between gap-3 md:flex-row md:items-end">
        <div>
          <p className="text-sm font-semibold uppercase tracking-wide text-teal">SQLite Operations</p>
          <h1 className="mt-1 text-3xl font-semibold">Inventory Management</h1>
        </div>
        <div className="flex gap-2">
          <div className="relative">
            <Search className="pointer-events-none absolute left-3 top-2.5 h-4 w-4 text-slate-400" aria-hidden />
            <input
              className="h-10 rounded-md border border-line pl-9 pr-3 outline-none focus:border-teal focus:ring-2 focus:ring-teal/20"
              placeholder="Search products"
              value={search}
              onChange={(event) => {
                setSearch(event.target.value);
                void loadProducts(event.target.value);
              }}
            />
          </div>
          <button className="rounded-md border border-line bg-white p-2" onClick={() => void loadProducts()} title="Refresh inventory">
            <RefreshCw className="h-5 w-5" aria-hidden />
          </button>
        </div>
      </div>

      {error && <p className="rounded-md bg-red-50 px-3 py-2 text-sm text-red-700">{error}</p>}

      <section className="card overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full min-w-[840px] border-collapse text-sm">
            <thead className="bg-slate-100 text-left text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-4 py-3">Product</th>
                <th className="px-4 py-3">Stock</th>
                <th className="px-4 py-3">Threshold</th>
                <th className="px-4 py-3">Price</th>
                <th className="px-4 py-3">Units Sold</th>
                <th className="px-4 py-3">Status</th>
                <th className="px-4 py-3">Actions</th>
              </tr>
            </thead>
            <tbody>
              {products.map((product) => {
                const low = product.stock <= product.threshold;
                return (
                  <tr key={product.id} className="border-t border-line">
                    <td className="px-4 py-3 font-medium">{product.product_name}</td>
                    <td className="px-4 py-3">
                      <input
                        className="w-24 rounded-md border border-line px-2 py-1"
                        type="number"
                        value={product.stock}
                        onChange={(event) =>
                          setProducts((current) =>
                            current.map((item) => (item.id === product.id ? { ...item, stock: Number(event.target.value) } : item))
                          )
                        }
                      />
                    </td>
                    <td className="px-4 py-3">
                      <input
                        className="w-24 rounded-md border border-line px-2 py-1"
                        type="number"
                        value={product.threshold}
                        onChange={(event) =>
                          setProducts((current) =>
                            current.map((item) => (item.id === product.id ? { ...item, threshold: Number(event.target.value) } : item))
                          )
                        }
                      />
                    </td>
                    <td className="px-4 py-3">${product.price.toFixed(2)}</td>
                    <td className="px-4 py-3">{product.units_sold}</td>
                    <td className="px-4 py-3">
                      <span className={`rounded-md px-2 py-1 text-xs font-medium ${low ? "bg-amber-50 text-amber" : "bg-emerald-50 text-emerald-700"}`}>
                        {low ? "Low stock" : "Healthy"}
                      </span>
                    </td>
                    <td className="px-4 py-3">
                      <div className="flex gap-2">
                        <button className="rounded-md border border-line p-2" onClick={() => void update(product.id, { stock: product.stock + 1 })} title="Increase stock">
                          <Plus className="h-4 w-4" aria-hidden />
                        </button>
                        <button className="rounded-md border border-line p-2" onClick={() => void update(product.id, { stock: Math.max(0, product.stock - 1) })} title="Decrease stock">
                          <Minus className="h-4 w-4" aria-hidden />
                        </button>
                        <button
                          className="rounded-md bg-teal p-2 text-white"
                          onClick={() => void update(product.id, { stock: product.stock, threshold: product.threshold })}
                          title="Save inventory row"
                        >
                          <Save className="h-4 w-4" aria-hidden />
                        </button>
                      </div>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
        {loading && <p className="p-4 text-sm text-slate-500">Loading inventory...</p>}
      </section>
    </div>
  );
}
