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
    el('scan').disabled = !!pending || !folders.length;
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
    if (drive) window.open('https://drive.google.com/open?id=' + encodeURIComponent(file.id), '_blank', 'noopener');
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
el('add').onclick = () => el('picker').showModal();
el('cancel').onclick = () => el('picker').close();
el('pick').onsubmit = event => {
    event.preventDefault();
    const field = el('folder');
    const input = field.value.trim();
    const match = input.match(/^https:\/\/drive\.google\.com\/drive\/(?:u\/\d+\/)?folders\/([\w-]+)(?:[?#].*)?$/);
    const id = match ? match[1] : input;
    if (!/^[\w-]{1,200}$/.test(id) || roots().includes(id) || folders.length >= 8) {
        field.setCustomValidity('Enter a different folder ID or link. Limit of eight folders.');
        field.reportValidity();
        return;
    }
    folders.add(new Option(id, id, false, true));
    el('picker').close();
    reset();
};
el('folder').oninput = event => event.target.setCustomValidity('');
el('picker').onclose = () => {
    el('folder').setCustomValidity('');
    el('pick').reset();
};
el('remove').onclick = () => {
    if (folders.selectedIndex < 0) return;

    folders.remove(folders.selectedIndex);
    if (folders.length) folders.selectedIndex = 0;
    reset();
};
el('scan').onclick = async () => {
    reset();
    pending = new AbortController();
    el('stop').disabled = false;
    el('progress').removeAttribute('value');
    const controls = ['add', 'remove', 'scan'];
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
render();
