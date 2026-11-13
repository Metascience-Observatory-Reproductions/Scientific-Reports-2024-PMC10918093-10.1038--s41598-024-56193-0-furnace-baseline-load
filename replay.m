% Regenerate the 'baseline load' column with MATLAB's default stream (also runs in GNU Octave).
%   rng('default'); u = rand(2976,1); generated = 8 + 0.3*u(2881:2976);
% Claimed cells: the 58 time nodes below, where published == generated at the printed precision.
claimed = [1 2 4 5 7 10 12 13 15 16 18 19 21 23 27 28 29 31 33 34 36 37 39 41 44 46 47 49 51 52 ...
           54 56 57 59 61 62 64 65 66 67 68 69 70 71 72 74 76 77 79 80 81 83 85 88 90 93 94 96];
if exist('OCTAVE_VERSION', 'builtin')
    rand('state', load('mt19937_seed5489_state.txt'));
else
    rng('default');
end
u = rand(2976, 1);
generated = 8 + 0.3 * u(2881:2976);
T = dlmread('furnace_inputs.csv', ',', 1, 0);
node = T(:, 1);
published = T(:, 5);
same = abs(published - generated) < 1e-12;   % printed to 13-14 decimals
reproduced = sum(same(claimed));
extra = sum(same) - reproduced;
fprintf('%d of %d claimed cells reproduced in MATLAB/Octave (%d unexpected extra matches).\n', ...
        reproduced, numel(claimed), extra);
