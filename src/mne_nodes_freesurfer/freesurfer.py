"""FreeSurfer-dependent Python callables exposed to MNE-Nodes.

mne-nodes imports the function selected by the placeholder below from mne, so
subprocess execution imports mne.bem directly and does not require this GUI plugin
to be installed inside WSL.
"""

# mne-nodes-category: FreeSurfer
# mne-nodes: mne.bem:make_watershed_bem -> subject
