function finite(value, name) {
  if (typeof value !== 'number' || !Number.isFinite(value)) {
    throw new TypeError(`${name} must be a finite number.`);
  }
}

function size(value, name) {
  if (!value || typeof value !== 'object') throw new TypeError(`${name} is required.`);
  for (const key of ['width', 'height']) {
    finite(value[key], `${name}.${key}`);
    if (value[key] <= 0) throw new RangeError(`${name}.${key} must be positive.`);
  }
}

function contained(frame, dialog) {
  size(frame, 'frame');
  size(dialog, 'dialog');
  finite(dialog.x, 'dialog.x');
  finite(dialog.y, 'dialog.y');
  if (dialog.x < 0 || dialog.y < 0 ||
      dialog.x + dialog.width > frame.width ||
      dialog.y + dialog.height > frame.height) {
    throw new RangeError('The dialog must be inside the frame.');
  }
}

export function fitTransform({ canvas, frame, scaling }) {
  if (scaling !== 'scale-down') {
    throw new Error('Confirm Fit width and height (scale-down) before computing coordinates.');
  }
  size(canvas, 'canvas');
  size(frame, 'frame');
  finite(canvas.x, 'canvas.x');
  finite(canvas.y, 'canvas.y');
  const scale = Math.min(1, canvas.width / frame.width, canvas.height / frame.height);
  return {
    scale,
    origin: {
      x: canvas.x + (canvas.width - frame.width * scale) / 2,
      y: canvas.y + (canvas.height - frame.height * scale) / 2,
    },
    frame: { width: frame.width, height: frame.height },
  };
}

export function framePoint(transform, point) {
  size(transform?.frame, 'transform.frame');
  finite(transform.scale, 'transform.scale');
  if (transform.scale <= 0) throw new RangeError('transform.scale must be positive.');
  finite(transform.origin?.x, 'transform.origin.x');
  finite(transform.origin?.y, 'transform.origin.y');
  finite(point?.x, 'point.x');
  finite(point?.y, 'point.y');
  if (point.x < 0 || point.y < 0 ||
      point.x >= transform.frame.width || point.y >= transform.frame.height) {
    throw new RangeError('The click point is outside the frame.');
  }
  return {
    x: transform.origin.x + point.x * transform.scale,
    y: transform.origin.y + point.y * transform.scale,
  };
}

export function outsideTargets({ frame, dialog }) {
  contained(frame, dialog);
  const right = dialog.x + dialog.width;
  const bottom = dialog.y + dialog.height;
  return [
    { name: 'top', x: 0, y: 0, width: frame.width, height: dialog.y },
    { name: 'bottom', x: 0, y: bottom, width: frame.width, height: frame.height - bottom },
    { name: 'left', x: 0, y: dialog.y, width: dialog.x, height: dialog.height },
    { name: 'right', x: right, y: dialog.y, width: frame.width - right, height: dialog.height },
  ].filter(region => region.width > 0 && region.height > 0);
}

export function modalMargins({ frame, dialog, minimum = 80 }) {
  contained(frame, dialog);
  finite(minimum, 'minimum');
  if (minimum < 0) throw new RangeError('minimum must be nonnegative.');
  const margins = {
    top: dialog.y,
    right: frame.width - dialog.x - dialog.width,
    bottom: frame.height - dialog.y - dialog.height,
    left: dialog.x,
  };
  return { pass: Object.values(margins).every(value => value >= minimum), minimum, margins };
}
