'use strict';
const el = id => document.getElementById(id);
const folders = el('folders');
const marked = new Set();


const statusText = text => el('status').textContent = text;
let result = null;

function reset() {
    result = null;
    el('progress').value = 0;
    marked.clear();
    statusText('Scan compares all listed folders.');
    render();
}

function preferred(group) {

    if (el('priority').value === 'Oldest modified') return group.at(-1);
    if (el('priority').value === 'Prefer selected folder') {
        return group.find(f => f.root === folders.value) || group[0];
    }
    return group[0];
}


let pending = null;
let visible = [];
function updateSelection() {
    el('all').disabled = !visible.length;
    el('all').checked = visible.length > 0 && marked.size === visible.length;
    el('all').indeterminate = marked.size > 0 && marked.size < visible.length;
    el('total').textContent = marked.size + ' selected';
    el('open').disabled = marked.size !== 1;
    for (const {box, file} of visible) {
        box.checked = marked.has(file.id);
        box.closest('tr').classList.toggle('selected', box.checked);
    }
}

function render() {
    const groups = result?.groups || [];
    const rows = el('rows');
    rows.replaceChildren();
    visible = [];
    const query = el('query').value.toLowerCase();
    const filter = el('mode').value;
    for (const [index, group] of groups.entries()) {
        const keeper = preferred(group);
        for (const file of [keeper, ...group.filter(f => f !== keeper)]) {
            const first = file === keeper;
            if (!file.path.toLowerCase().includes(query) ||
                (filter !== 'All' && filter !== (first ? 'Recommended' : 'Duplicates'))) continue;
            const row = rows.insertRow();
            if (first) row.className = 'keeper';
            const box = document.createElement('input');
            box.type = 'checkbox';
            box.setAttribute('aria-label', 'Select ' + file.path);
            row.insertCell().append(box);
            for (const value of [index + 1, first ? 'Recommended' : 'Duplicate',
                file.path.split('/').pop(), file.size.toLocaleString() + ' B',
                new Date(file.time * 1000).toLocaleString(), file.path]) {
                row.insertCell().textContent = value;
            }
            row.lastChild.title = file.id;
            visible.push({file, box, first});
            box.onchange = () => {
                if (box.checked) marked.add(file.id);
                else marked.delete(file.id);
                updateSelection();
            };
            row.onclick = event => {
                if (event.target !== box) {
                    marked.clear();
                    marked.add(file.id);
                    updateSelection();
                }
            };
        }
    }
    const ids = new Set(visible.map(item => item.file.id));
    for (const id of marked) if (!ids.has(id)) marked.delete(id);
    el('counts').textContent = groups.length + (groups.length === 1 ? ' group · ' : ' groups · ') + visible.length + ' files shown';
    el('scan').disabled = !!pending || !folders.length;
    el('empty').hidden = !!visible.length;
    el('empty').textContent = !result ? ''
        : groups.length ? 'No rows match the filter.' : 'No comparable duplicates found.';
    updateSelection();
}

el('all').onchange = () => {
    marked.clear();
    if (el('all').checked) visible.forEach(({file}) => marked.add(file.id));
    updateSelection();
};
el('recommend').onclick = () => {
    marked.clear();
    visible.filter(item => item.first).forEach(({file}) => marked.add(file.id));
    updateSelection();
};
el('refresh').onclick = el('priority').onchange = folders.onchange = render;
el('query').oninput = el('mode').onchange = render;
el('search').onclick = () => {
    const panel = el('filters');
    panel.hidden = !panel.hidden;
    el('search').setAttribute('aria-expanded', String(!panel.hidden));
    if (!panel.hidden) el('query').focus();
    else {
        el('query').value = '';
        el('mode').value = 'All';
        render();
    }
};
function directoryStore() {
    return new Promise((resolve, reject) => {
        const open = indexedDB.open('file-intelligence', 1);
        open.onupgradeneeded = () => open.result.createObjectStore('folders');
        open.onerror = () => reject(open.error);
        open.onsuccess = () => resolve(open.result);
    });
}
async function handleRecord(key, handle) {
    const db = await directoryStore();
    try {
        return await new Promise((resolve, reject) => {
            const tx = db.transaction('folders', handle === undefined ? 'readonly' : 'readwrite');
            const store = tx.objectStore('folders');
            const request = handle === undefined ? store.get(key) : handle ? store.put(handle, key) : store.delete(key);
            tx.oncomplete = () => resolve(request.result);
            tx.onabort = () => reject(tx.error);
        });
    } finally {
        db.close();
    }
}

const handles = new Map();
const entries = new Map();
const local = location.hostname === '127.0.0.1';
const key = 'file-intelligence.folders.v1';

function showFolders(selected) {
    folders.replaceChildren();
    for (const label of handles.keys()) {
        folders.add(new Option(label.replace(/^Folder · /, ''), label, false, selected === label));
    }
    if (folders.length && folders.selectedIndex < 0) folders.selectedIndex = 0;
    entries.clear();
    reset();
}

async function restore() {
    el('add').disabled = true;
    try {
        const saved = JSON.parse(localStorage.getItem(key)) || {};
        for (const label of saved.local || []) {
            const handle = await handleRecord(label);
            if (handle) handles.set(label, handle);
        }
        showFolders();
        if (handles.size !== (saved.local || []).length) statusText('Re-select previously typed paths using This Computer.');
    } catch {
        showFolders();
        statusText('Could not restore folders. Check site storage permissions.');
    } finally {
        el('add').disabled = false;
    }
}

function saveList() {
    const saved = JSON.parse(localStorage.getItem(key)) || {};
    localStorage.setItem(key, JSON.stringify({local: [...handles.keys()], drive: saved.drive || []}));
}

el('add').onclick = () => el('picker').showModal();
el('cancel').onclick = () => el('picker').close();
el('local').onclick = async () => {
    el('picker').close();
    if (!local || !window.showDirectoryPicker) {
        return statusText('Use Chrome or Edge at http://127.0.0.1:8000 to choose a folder.');
    }
    await addDirectory(() => window.showDirectoryPicker({mode:'read'}));
};

folders.ondragover = event => event.preventDefault();
folders.ondrop = async event => {
    event.preventDefault();
    const items = [...event.dataTransfer.items].filter(item => item.kind === 'file');
    if (items.length !== 1 || !items[0].getAsFileSystemHandle) {
        return statusText('Drop one folder at a time in Chrome or Edge.');
    }
    await addDirectory(() => items[0].getAsFileSystemHandle());
};

async function addDirectory(pick) {
    if (pending || el('add').disabled || !local) return;
    el('add').disabled = true;
    try {
        const handle = await pick();
        if (pending) return;
        if (!handle || handle.kind !== 'directory') return statusText('Choose a folder.');
        for (const [label, old] of handles) {
            if (await old.isSameEntry(handle)) {
                folders.value = label;
                return statusText('Folder already listed.');
            }
            if (await old.resolve(handle) || await handle.resolve(old)) {
                return statusText('Folders overlap. Keep just the parent or choose separate folders.');
            }
        }
        const base = 'Folder · ' + handle.name;
        let label = base;
        for (let i = 2; handles.has(label); i++) label = base + ' (' + i + ')';
        handles.set(label, handle);
        showFolders(label);
        try {
            await handleRecord(label, handle);
            saveList();
        } catch {
            statusText('Added for this session only. Browser storage unavailable.');
        }
    } catch (error) {
        if (error.name === 'AbortError') {
            if (!result) statusText('Scan compares all listed folders.');
            return;
        }
        statusText('Folder access failed. Check permissions or drop a folder from File Explorer.');
    } finally {
        el('add').disabled = false;
    }
}
el('remove').onclick = async () => {
    const label = folders.value;
    if (!label || pending) return;
    handles.delete(label);
    showFolders();
    try {
        saveList();
        await handleRecord(label, null);
    } catch {
        statusText('Could not clear stored selection. Check browser storage.');
    }
};
el('open').onclick = async () => {
    const entry = entries.get([...marked][0]);
    if (!entry) return;
    try {
        const file = await entry.handle.getFile();
        el('filename').textContent = entry.path;
        const preview = el('contents');
        preview.textContent = file.type.startsWith('text/') || /\.(txt|csv|md|log|json)$/i.test(file.name)
            ? await file.slice(0, 65536).text()
            : 'Preview unavailable for this file type. Open it in File Explorer.';
        el('preview').showModal();
    } catch { statusText('File unavailable. Reconnect and rescan.'); }
};
el('stop').onclick = () => pending?.abort();
el('close').onclick = () => {
    pending?.abort();
    document.querySelector('main').hidden = true;
    el('closed').hidden = false;
};

async function post(route, body, signal, headers = {}) {
    if (!local) throw new Error('Use the local server at 127.0.0.1.');
    const response = await fetch(route, {
        method: 'POST', signal, redirect: 'error', mode: 'same-origin',
        headers: {'Accept':'application/json', 'Content-Type':'application/json',
            'X-CSRF-TOKEN': document.querySelector('meta[name="csrf-token"]').content, ...headers},
        body: body instanceof Blob ? body : JSON.stringify(body)
    });
    if (!response.ok) throw new Error('Local PHP scan failed (' + response.status + '). Reload and retry with smaller folders.');
    return response.json();
}

async function inventory(folder, root, path, stats, signal) {
    const system = new Set(['$recycle.bin', 'system volume information']);
    try {
        for await (const child of folder.values()) {
            signal.throwIfAborted();
            const full = path + '/' + child.name;
            if (child.kind === 'directory') {
                if (!system.has(child.name.toLowerCase())) await inventory(child, root, full, stats, signal);
                continue;
            }
            try {
                const file = await child.getFile();
                entries.set(entries.size, {handle: child, root, path: full, size: file.size, modified: file.lastModified});
                if (entries.size % 100 === 0) statusText('Listing ' + entries.size + ' files…');
            } catch { stats.skipped++; }
        }
    } catch (error) {
        signal.throwIfAborted();
        if (!(error instanceof DOMException)) throw error;
        stats.skipped++;
    }
}

async function digest(entry, signal) {
    const file = await entry.handle.getFile();
    if (file.size !== entry.size || file.lastModified !== entry.modified) return null;
    let state = '';
    const block = 1024 * 1024;
    for (let start = 0; start < file.size; start += block) {
        const end = Math.min(start + block, file.size);
        const answer = await post('/digest', file.slice(start, end), signal, {
            'Content-Type':'application/octet-stream', 'X-Hash-State':state,
            'X-Final': end === file.size ? '1' : '0'
        });
        if (answer.digest) return answer.digest;
        state = answer.state;
    }
}

el('scan').onclick = async () => {
    if (pending || !handles.size || !local) return;
    reset();
    entries.clear();
    pending = new AbortController();
    const {signal} = pending;
    const controls = ['add','remove','scan'];
    controls.forEach(id => el(id).disabled = true);
    el('stop').disabled = false;
    el('progress').removeAttribute('value');
    const stats = {skipped:0};
    let started;
    try {
        for (const handle of handles.values()) {
            if (await handle.requestPermission({mode:'read'}) !== 'granted') {
                throw new Error('Grant folder access and click Scan again.');
            }
        }
        started = performance.now();
        statusText('Listing files…');
        for (const [label, handle] of handles) {
            await inventory(handle, label, label.replace(/^Folder · /, ''), stats, signal);
        }
        const sizes = Array.from(entries.values(), entry => entry.size);
        const matches = new Set(await post('/candidates', sizes, signal));
        const candidates = [...entries].filter(([, entry]) => matches.has(entry.size));
        const records = [];
        el('progress').value = 0;
        for (const [index, [id, entry]] of candidates.entries()) {
            signal.throwIfAborted();
            statusText('PHP hashing ' + (index + 1) + ' / ' + candidates.length + ' · ' + entry.path);
            let hash;
            try { hash = await digest(entry, signal); }
            catch (error) {
                signal.throwIfAborted();
                if (!(error instanceof DOMException)) throw error;
            }
            if (hash) records.push([id, entry.size, hash, new Date(entry.modified).toISOString()]);
            else stats.skipped++;
            el('progress').value = 100 * (index + 1) / candidates.length;
        }
        const response = await post('/scan', records, signal);
        signal.throwIfAborted();
        for (const group of response.groups) {
            for (const file of group) {
                const entry = entries.get(file.id);
                file.path = entry.path;
                file.root = entry.root;
                file.time = entry.modified / 1000;
            }
        }
        result = response;
        const seconds = ((performance.now() - started) / 1000).toFixed(1);
        statusText(entries.size + ' files · ' + records.length + ' hashed · ' + seconds + ' s · ' +
            (stats.skipped ? 'Incomplete, skipped files/folders: ' + stats.skipped : 'Complete'));
    } catch (error) {
        statusText(signal.aborted ? 'Scan stopped.' : error.message || 'Scan interrupted.');
    } finally {
        pending = null;
        el('stop').disabled = true;
        el('progress').value = result ? 100 : 0;
        controls.forEach(id => el(id).disabled = false);
        render();
    }
};
restore();
