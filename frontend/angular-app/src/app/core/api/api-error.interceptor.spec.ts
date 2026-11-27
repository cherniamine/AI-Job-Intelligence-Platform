import { HttpErrorResponse } from '@angular/common/http';

import { toApiError } from './api-error.interceptor';

describe('toApiError', () => {
  it('reads the backend error envelope', () => {
    const result = toApiError(
      new HttpErrorResponse({
        status: 422,
        error: { error: { code: 'validation_error', message: 'Invalid.', request_id: 'r1' } },
      }),
    );

    expect(result.code).toBe('validation_error');
    expect(result.requestId).toBe('r1');
  });

  it('handles a proxy error page', () => {
    const result = toApiError(new HttpErrorResponse({ status: 502, error: '<html></html>' }));

    expect(result.code).toBe('unexpected_response');
    expect(result.message).toContain('502');
  });

  it('identifies network failures', () => {
    expect(toApiError(new HttpErrorResponse({ status: 0 })).kind).toBe('network');
  });
});
