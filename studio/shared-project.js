/* PAUL AI STUDIOS shared local project bridge
 * Browser-only. No network requests. Use from any workspace:
 * await PaulProjectBridge.open(); await PaulProjectBridge.update(p => { ... });
 */
(function (root) {
  'use strict';
  const DB_NAME = 'paul-ai-studios-local';
  const DB_VERSION = 1;
  let dbPromise;
  function open() {
    if (dbPromise) return dbPromise;
    dbPromise = new Promise((resolve, reject) => {
      if (!root.indexedDB) return reject(new Error('IndexedDB is unavailable.'));
      const request = indexedDB.open(DB_NAME, DB_VERSION);
      request.onupgradeneeded = () => {
        const db = request.result;
        if (!db.objectStoreNames.contains('projects')) db.createObjectStore('projects', { keyPath: 'project_id' });
        if (!db.objectStoreNames.contains('settings')) db.createObjectStore('settings', { keyPath: 'key' });
      };
      request.onsuccess = () => resolve(request.result);
      request.onerror = () => reject(request.error || new Error('Could not open local project storage.'));
    });
    return dbPromise;
  }
  async function request(mode, action) {
    const db = await open();
    return new Promise((resolve, reject) => {
      const tx = db.transaction('projects', mode);
      const req = action(tx.objectStore('projects'));
      req.onsuccess = () => resolve(req.result);
      req.onerror = () => reject(req.error || new Error('Project storage request failed.'));
      tx.onabort = () => reject(tx.error || new Error('Project storage transaction failed.'));
    });
  }
  function normalize(project) {
    if (!project || project.format_version !== 1 || typeof project.project_id !== 'string') throw new Error('No valid PAUL AI project is open.');
    project.settings ||= {};
    project.characters ||= [];
    project.environments ||= [];
    project.scenes ||= [];
    project.animation_tracks ||= [];
    project.rigs ||= [];
    project.poses ||= [];
    project.audio_cues ||= [];
    project.production_manifests ||= [];
    project.assets ||= [];
    project.scene_blockings ||= [];
    project.series ||= [];
    return project;
  }
  async function list() {
    return (await request('readonly', store => store.getAll())).sort((a,b) => (b.updated_at || '').localeCompare(a.updated_at || ''));
  }
  async function get(id) {
    const project = await request('readonly', store => store.get(id));
    return project ? normalize(project) : null;
  }
  async function current() {
    const id = new URLSearchParams(location.search).get('project') || localStorage.getItem('paul-ai-studios-last-project');
    return id ? get(id) : null;
  }
  async function save(project) {
    normalize(project);
    project.updated_at = new Date().toISOString();
    await request('readwrite', store => store.put(project));
    localStorage.setItem('paul-ai-studios-last-project', project.project_id);
    root.dispatchEvent(new CustomEvent('paul-project-saved', { detail: { project_id: project.project_id, name: project.name } }));
    return project;
  }
  async function update(mutator, options) {
    const opts = options || {};
    let project = opts.project || await current();
    if (!project && opts.create !== false) {
      const now = new Date().toISOString();
      project = { format_version: 1, project_id: (crypto.randomUUID ? crypto.randomUUID() : 'project-' + Date.now()), name: opts.name || 'My First Film', created_at: now, updated_at: now, settings: {}, story: null, characters: [], environments: [], scenes: [], animation_tracks: [], rigs: [], poses: [], audio_cues: [], assets: [], export: { width: 1280, height: 720, fps: 24, format: 'webm' } };
    }
    if (!project) throw new Error('Open a project in My Projects first.');
    const result = await mutator(project);
    await save(project);
    return { project, result };
  }
  async function upsert(collection, items, idKey, options) {
    if (!Array.isArray(items)) items = [items];
    return update(project => {
      if (!Array.isArray(project[collection])) throw new Error('Unknown project collection: ' + collection);
      const key = idKey || ({ characters: 'character_id', environments: 'environment_id', scenes: 'scene_id', animation_tracks: 'track_id', rigs: 'rig_id', poses: 'pose_id', audio_cues: 'cue_id', assets: 'asset_id', scene_blockings: 'layout_id', series: 'series_id' })[collection];
      if (!key) throw new Error('An ID field is required for this collection.');
      for (const item of items) {
        if (!item || typeof item !== 'object' || !item[key]) throw new Error('Imported item is missing ' + key + '.');
        const index = project[collection].findIndex(existing => existing[key] === item[key]);
        if (index >= 0 && options && options.replace) project[collection][index] = item;
        else if (index >= 0) throw new Error('Duplicate ' + key + ': ' + item[key]);
        else project[collection].push(item);
      }
      return items.length;
    }, options);
  }
  root.PaulProjectBridge = Object.freeze({ open, list, get, current, save, update, upsert });
})(window);
