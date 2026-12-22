% Regenerate the three supplementary data files of Xie et al. (PLOS One 2025, e0315322)
% with MATLAB's default generator and compare them with the published values.
% Runs in MATLAB (rng('default')) and in GNU Octave (which loads MATLAB's seed-5489 state from
% mt19937_seed5489_state.txt). Compares the committed transcription (rows 1-200 of all 150
% columns of each file) and, if data/*.mat are present (python fetch_data.py), every cell.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));   % = MATLAB rng('default')
else
  rng('default');
end
u = rand(10000, 150);                % one matrix, filled column by column

vehicles = {'A', 'D', 'F'};
files    = {'pone.0315322.s001.mat', 'pone.0315322.s002.mat', 'pone.0315322.s003.mat'};
lo = [  2,  60, 80, 0, 18;           % vehicle A: columns 1-30, 31-60, 61-90, 91-120, 121-150
       -5,  70, 80, 0, 18;           % vehicle D
      -25,  70, 80, 0, 18];          % vehicle F
hi = [  8,  95, 120, 2, 22;
        0,  98, 120, 2, 22;
      -15,  95, 120, 2, 22];

T = csvread('PLOS-One-2025-PMC11892858-10.1371--journal.pone.0315322-cold-chain-sensor-data.csv', 1, 2);
n_ok = 0; n_all = 0; f_ok = 0; f_all = 0;
have = all(cellfun(@(f) exist(fullfile('data', f), 'file') == 2, files));
for v = 1:3
  g = zeros(10000, 150);
  for k = 1:5
    cols = 30*(k-1)+1 : 30*k;
    g(:, cols) = lo(v, k) + (hi(v, k) - lo(v, k)) * u(:, cols);
  end
  pub = T(200*(v-1)+1 : 200*v, 2:151);        % rows 1-200 of this vehicle's file
  same = sum(sum(pub == g(1:200, :)));
  printf('vehicle %s, transcribed rows 1-200: %d of %d cells identical\n', vehicles{v}, same, numel(pub));
  n_ok = n_ok + same; n_all = n_all + numel(pub);
  if have
    S = load(fullfile('data', files{v}));
    same = sum(sum(S.data == g));
    printf('vehicle %s, data/%s: %d of %d cells identical\n', vehicles{v}, files{v}, same, numel(S.data));
    f_ok = f_ok + same; f_all = f_all + numel(S.data);
  end
end
if have
  printf('%d of %d transcribed cells reproduced exactly.\n', n_ok, n_all);
  printf('%d of %d cells of the three published files reproduced exactly in MATLAB/Octave.\n', f_ok, f_all);
else
  printf('%d of %d transcribed cells reproduced exactly in MATLAB/Octave.\n', n_ok, n_all);
end
if n_ok ~= n_all || f_ok ~= f_all
  exit(1);
end
