import { HttpErrorResponse, HttpInterceptorFn } from '@angular/common/http';
import { catchError, throwError } from 'rxjs';

import { ApiError } from './api-error';

interface ErrorEnvelope {
  error: { code: string; message: string; request_id?: string };
}

function isEnvelope(body: unknown): body is ErrorEnvelope {
  const error = (body as Partial<ErrorEnvelope> | null)?.error;
  return typeof error?.code === 'string' && typeof error.message === 'string';
}

export function toApiError(response: HttpErrorResponse): ApiError {
  if (response.status === 0) {
    return new ApiError('network', 0, 'network_error', 'The API could not be reached.');
  }
  if (isEnvelope(response.error)) {
    const { code, message, request_id } = response.error.error;
    return new ApiError('http', response.status, code, message, request_id);
  }
  // Typically a proxy answering while the API is down.
  return new ApiError(
    'http',
    response.status,
    'unexpected_response',
    `The API request failed with status ${response.status}.`,
  );
}

export const apiErrorInterceptor: HttpInterceptorFn = (request, next) =>
  next(request).pipe(
    catchError((error: unknown) =>
      throwError(() => (error instanceof HttpErrorResponse ? toApiError(error) : error)),
    ),
  );
