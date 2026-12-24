'use strict';
const el = id => document.getElementById(id);
const folders = el('folders');
const marked = new Set();

const roots = () => Array.from(folders.options, o => o.value);
const statusText = text => el('status').textContent = text;
let result = null;

function reset() {
    result = null;
    el('progress').value = 0;
    marked.clear();
    statusText('Scan all listed folders to compare files.');
    render();
}

function preferred(group) {

    if (el('priority').value === 'Oldest modified') return group.at(-1);
    if (el('priority').value === 'Prefer selected folder') {
        return group.find(f => f.root === folders.value) || group[0];
    }
    return group[0];
}

const drive = document.querySelector('main').dataset.source === 'drive';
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
    el('scan').disabled = !!pending || !folders.length || !canScan();
    el('empty').hidden = !!visible.length;
    el('empty').textContent = !result ? 'Run a scan to compare your folders.'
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
el('open').onclick = () => {
    const {file} = visible.find(item => marked.has(item.file.id));
    if (source.value === 'drive') window.open('https://drive.google.com/open?id=' + encodeURIComponent(file.id), '_blank', 'noopener');
    else {
        el('filename').textContent = file.path;
        el('preview').showModal();
    }
};
el('bin').disabled = !drive;
el('bin').onclick = () => window.open('https://drive.google.com/drive/trash', '_blank', 'noopener');
el('stop').onclick = () => pending?.abort();
el('close').onclick = () => {
    pending?.abort();
    document.querySelector('main').hidden = true;
    el('closed').hidden = false;
};
const source = el('source');
const storageKey = 'file-intelligence.folders.v1';
const lists = {demo: ['Work','Backup'], local: [], drive: []};
const hints = {
    demo: 'Scan compares the sample folders.',
    local: 'Saved on this browser. Local scanning is not connected yet.',
    drive: drive ? 'Scan compares the listed Google Drive folders.' : 'Folders saved. Connect Google Drive to scan.'
};
const canScan = () => (!drive && source.value === 'demo') || (source.value === 'drive' && drive);
let storageAvailable = true;
try {
    const saved = JSON.parse(localStorage.getItem(storageKey));
    if (saved) {
        for (const key of Object.keys(lists)) {
            if (Array.isArray(saved[key]) && saved[key].every(v => typeof v === 'string')) lists[key] = saved[key];
        }
    }
    source.value = saved?.active === 'local' ? 'local' : drive ? 'drive' : saved?.active || 'demo';
    if (!source.value) source.value = drive ? 'drive' : 'demo';
} catch {
    storageAvailable = false;
    source.value = drive ? 'drive' : 'demo';
}

function displayList(index = 0) {
    el("sourceLabel").textContent = source.selectedOptions[0].textContent + " · Read only";
    folders.replaceChildren();
    lists[source.value].forEach((path, i) => folders.add(new Option(path, path, false, i === index)));
    reset();
    if (storageAvailable) {
        try {
            localStorage.setItem(storageKey, JSON.stringify({...lists, active: source.value}));
        } catch {
            storageAvailable = false;
        }
    }
    statusText(hints[source.value] + (storageAvailable ? '' : ' Browser storage unavailable. Changes are temporary.'));
    el('bin').disabled = source.value !== 'drive' || !drive;
}
source.onchange = () => displayList();
el('add').onclick = () => {
    el('entry').hidden = true;
    el('picker').showModal();
};
el('cancel').onclick = () => el('picker').close();
let choice;
for (const button of document.querySelectorAll('[data-pick]')) {
    button.onclick = () => {
        choice = button.dataset.pick;
        el('entry').hidden = false;
        el('browse').hidden = choice !== 'local' || !window.showDirectoryPicker;
        el('folder').value = '';
        el('folder').setCustomValidity('');
        el('folder').hidden = choice === 'demo';
        el('sample').hidden = choice !== 'demo';
        el('hint').textContent = {
            local: 'Paste a Windows folder path from File Explorer, including a drive root such as D:\\. Saved for local scanning later.',
            drive: 'Enter a Google Drive folder link or ID. For Drive for desktop use This Computer.',
            demo: 'Choose a sample folder.'
        }[choice];
        el(choice === 'demo' ? 'sample' : 'folder').focus();
    };
}
el('folder').oninput = () => el('folder').setCustomValidity('');
el('pick').onsubmit = event => {
    event.preventDefault();
    if (el('entry').hidden) return;
    const field = el('folder');
    const invalid = msg => { field.setCustomValidity(msg); field.reportValidity(); };
    let path = choice === 'demo' ? el('sample').value : field.value.trim();
    if (choice === 'drive') {
        const match = path.match(/^https:\/\/drive\.google\.com\/drive\/(?:u\/\d+\/)?folders\/([\w-]+)\/?(?:[?#].*)?$/);
        if (match) path = match[1];
        if (!/^[\w-]{1,200}$/.test(path)) return invalid('Enter a Google Drive folder link or ID.');
    }
    if (choice === 'local') {
        path = path.replace(/^"(.*)"$/, '$1').replaceAll('/', '\\');
        if (!/^[a-z]:\\/i.test(path) || /[<>:"|?*]/.test(path.slice(2)) ||
            path.split('\\').some(s => s === '.' || s === '..')) return invalid('Use a full Windows path beginning with a drive letter.');
        path = path[0].toUpperCase() + ':\\' + path.slice(3).split('\\').filter(Boolean).join('\\');
    }
    const list = lists[choice];
    const index = list.findIndex(v => choice === 'local' ? v.toLowerCase() === path.toLowerCase() : v === path);
    if (index < 0) {
        if (choice === 'drive' && list.length >= 8) return invalid('Limit of eight Drive folders.');
        list.push(path);
    }
    source.value = choice;
    displayList(index < 0 ? list.length - 1 : index);
    if (index >= 0) statusText('Folder already listed.');
    el('picker').close();
};
el('remove').onclick = () => {
    if (folders.selectedIndex < 0) return;
    if (source.value === 'local' && folders.value.startsWith('Folder · ')) {
        handleRecord(folders.value, null).catch(() => statusText('Clear site data to remove the saved browser handle.'));
    }
    lists[source.value].splice(folders.selectedIndex, 1);
    displayList();
};
el('scan').onclick = async () => {
    if (!canScan() || pending || !folders.length) return;
    reset();
    pending = new AbortController();
    el('stop').disabled = false;
    el('progress').removeAttribute('value');
    const controls = ['add', 'remove', 'scan', 'source'];
    controls.forEach(id => el(id).disabled = true);
    statusText('Comparing file metadata…');
    try {
        const response = await fetch('/scan', {
            method: 'POST', signal: pending.signal,
            headers: {'Content-Type': 'application/json', 'Accept': 'application/json',
                'X-CSRF-TOKEN': document.querySelector('meta[name="csrf-token"]').content},
            body: JSON.stringify({roots: roots(), source: document.querySelector('main').dataset.source})
        });
        if (!response.ok) {
            statusText([401,419].includes(response.status) ? 'Session expired. Reload and reconnect.'
                : 'Scan incomplete. Check access or try smaller folders.');
            return;
        }
        result = await response.json();
        statusText(result.count + ' files scanned · ' +
            result.skipped + ' skipped');
    } catch {
        statusText(pending.signal.aborted ? 'Stopped waiting for scan results.' : 'Scan interrupted. Check your connection and retry.');
    } finally {
        pending = null;
        el('stop').disabled = true;
        el('progress').value = result ? 100 : 0;
        controls.forEach(id => el(id).disabled = false);
        render();
    }
};
displayList();
// Store the browser's read-only directory handle locally. Never send it to PHP.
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
el('browse').onclick = async () => {
    try {
        const handle = await window.showDirectoryPicker({mode:'read'});
        const base = 'Folder · ' + handle.name;
        let label = base;
        for (const key of lists.local.filter(k => k.startsWith('Folder · '))) {
            const old = await handleRecord(key);
            if (old && await handle.isSameEntry(old)) {
                source.value = 'local';
                displayList(lists.local.indexOf(key));
                statusText('Folder already listed.');
                el('picker').close();
                return;
            }
        }
        for (let i = 2; lists.local.includes(label); i++) label = base + ' (' + i + ')';
        await handleRecord(label, handle);
        lists.local.push(label);
        source.value = 'local';
        displayList(lists.local.length - 1);
        el('picker').close();
    } catch (error) {
        if (error.name !== 'AbortError') statusText('Browser picker unavailable. Paste a Windows folder path.');
    }
};
