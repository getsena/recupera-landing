import { test, expect } from '@playwright/test'

import { OWNER_FRANCISCO, OWNER_LORETO, createDeal, ownerFor } from '@/lib/lead/hubspot'

// Captura el owner del POST que crea el negocio.
function captureDealOwner() {
  let owner: string | undefined
  const original = globalThis.fetch
  globalThis.fetch = (async (_url: string, init: RequestInit) => {
    if (init.method === 'POST') owner = JSON.parse(String(init.body)).properties.hubspot_owner_id
    return new Response(JSON.stringify({ id: 'deal-1' }), {
      status: 200,
      headers: { 'Content-Type': 'application/json' },
    })
  }) as typeof fetch
  return { owner: () => owner, restore: () => (globalThis.fetch = original) }
}

const DEAL = { dealname: 'Recupera — Acme SpA', description: 'Prioridad: A' }

test.describe('owner según el origen del lead', () => {
  test('los leads de Ads quedan con Loreto y cualquier otro origen con Francisco', () => {
    expect(ownerFor('Ads')).toBe(OWNER_LORETO)
    expect(ownerFor('Orgánico')).toBe(OWNER_FRANCISCO)
    expect(ownerFor('')).toBe(OWNER_FRANCISCO)
  })

  test('el negocio de un lead de Ads se crea con Loreto', async () => {
    const m = captureDealOwner()
    try {
      await createDeal('tok', 'c-1', DEAL, false, ownerFor('Ads'))
      expect(m.owner()).toBe(OWNER_LORETO)
    } finally {
      m.restore()
    }
  })

  test('sin owner explícito el negocio queda con Francisco', async () => {
    const m = captureDealOwner()
    try {
      await createDeal('tok', 'c-1', DEAL)
      expect(m.owner()).toBe(OWNER_FRANCISCO)
    } finally {
      m.restore()
    }
  })
})
