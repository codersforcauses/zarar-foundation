"use client";

import { zodResolver } from "@hookform/resolvers/zod";
import { Controller, useForm } from "react-hook-form";
import * as z from "zod";

import { Button } from "@/components/ui/button";
import { Checkbox } from "@/components/ui/checkbox";
import {
  Field,
  FieldDescription,
  FieldError,
  FieldGroup,
  FieldLabel,
  FieldLegend,
  FieldSet,
} from "@/components/ui/field";
import { Input } from "@/components/ui/input";
import { RadioGroup, RadioGroupItem } from "@/components/ui/radio-group";
import { Textarea } from "@/components/ui/textarea";

/**
 * An option from a group input such as Radio or Checkbox.
 */
type FormOption = {
  id: string;
  label: string;
};

/**
 * Options for the Availability field of the form. (Radio Group).
 */
const availability_options: FormOption[] = [
  { id: "5-10", label: "5-10" },
  { id: "10-15", label: "10-15" },
  { id: "15-20", label: "15-20" },
  { id: "20-25", label: "20-25" },
  { id: "25+", label: "25+" },
];

/**
 * Options for the Volunttering field of the form. (Checkbox Group).
 */
const volunteering_options: FormOption[] = [
  { id: "fundraising", label: "Fundraising" },
  { id: "programs", label: "Programs" },
  { id: "office-support", label: "Office Support" },
  { id: "raise-awareness", label: "Raise Awareness" },
  { id: "marketing", label: "Marketing" },
  { id: "other", label: "Other" },
];

/**
 * Default error message to display when a required field has no input.
 */
const requiredMessage = "This field is required.";

/**
 * Zod schema for the Volunteering form.
 */
const schema = z.object({
  first_name: z.string().min(1, requiredMessage),
  last_name: z.string().min(1, requiredMessage),
  email: z.email("Must be a valid email address"),
  phone_number: z.optional(z.string()),
  skills: z.optional(z.string()),
  availability: z.enum(
    availability_options.map((option) => option.id),
    requiredMessage,
  ),
  volunteering: z
    .array(
      z.enum(
        volunteering_options.map((option) => option.id),
        requiredMessage,
      ),
    )
    .min(1, requiredMessage),
  privacy_policy: z.literal(true, "You must agree to our privacy policy."),
});

export function VolunteerForm() {
  const form = useForm<z.infer<typeof schema>>({
    resolver: zodResolver(schema),
    mode: "onChange",
    defaultValues: {
      first_name: "",
      last_name: "",
      email: "",
      phone_number: undefined,
      skills: undefined,
      availability: undefined,
      volunteering: [],
      privacy_policy: undefined,
    },
  });

  /**
   * Called upon submit form (after passing zod validation).
   *
   * @param data Form data.
   */
  const onSubmit = (data: z.infer<typeof schema>) => {
    // Submit the form data
    console.log(data);
  };

  return (
    <div className="flex w-full max-w-3xl flex-col items-center gap-3 p-6">
      <h1 className="text-forest text-center text-2xl font-bold">
        ZARAR FOUNDATION - VOLUNTEER FORM
      </h1>
      <p className="text-center">
        Volunteer today and your application will be reviewed by an
        administrator!
      </p>
      <form
        onSubmit={form.handleSubmit(onSubmit)}
        className="flex w-full flex-col gap-6 rounded-xl border p-3 text-black"
      >
        {/* NAME */}
        <div className="flex w-full flex-col gap-6 sm:flex-row sm:gap-3">
          <Controller
            name="first_name"
            control={form.control}
            render={({ field, fieldState }) => (
              <Field className="w-full" data-invalid={fieldState.invalid}>
                <FieldLabel htmlFor={field.name}>First Name *</FieldLabel>
                <Input
                  {...field}
                  id={field.name}
                  aria-invalid={fieldState.invalid}
                />
                {fieldState.invalid && (
                  <FieldError errors={[fieldState.error]} />
                )}
              </Field>
            )}
          />
          <Controller
            name="last_name"
            control={form.control}
            render={({ field, fieldState }) => (
              <Field className="w-full" data-invalid={fieldState.invalid}>
                <FieldLabel htmlFor={field.name}>Last Name *</FieldLabel>
                <Input
                  {...field}
                  id={field.name}
                  aria-invalid={fieldState.invalid}
                />
                {fieldState.invalid && (
                  <FieldError errors={[fieldState.error]} />
                )}
              </Field>
            )}
          />
        </div>
        {/* EMAIL */}
        <Controller
          name="email"
          control={form.control}
          render={({ field, fieldState }) => (
            <Field className="w-full" data-invalid={fieldState.invalid}>
              <FieldLabel htmlFor={field.name}>Email *</FieldLabel>
              <Input
                {...field}
                id={field.name}
                aria-invalid={fieldState.invalid}
              />
              {fieldState.invalid && <FieldError errors={[fieldState.error]} />}
            </Field>
          )}
        />
        {/* PHONE NUMBER */}
        <Controller
          name="phone_number"
          control={form.control}
          render={({ field, fieldState }) => (
            <Field className="w-full" data-invalid={fieldState.invalid}>
              <FieldLabel htmlFor={field.name}>Phone Number</FieldLabel>
              <Input
                {...field}
                id={field.name}
                aria-invalid={fieldState.invalid}
              />
              {fieldState.invalid && <FieldError errors={[fieldState.error]} />}
            </Field>
          )}
        />
        {/* SKILLS */}
        <Controller
          name="skills"
          control={form.control}
          render={({ field, fieldState }) => (
            <Field className="w-full" data-invalid={fieldState.invalid}>
              <FieldLabel htmlFor={field.name}>Skills</FieldLabel>
              <FieldDescription>
                Please briefly describe your skills (in less than 250 words).
              </FieldDescription>
              <Textarea
                {...field}
                id={field.name}
                aria-invalid={fieldState.invalid}
              />
              {fieldState.invalid && <FieldError errors={[fieldState.error]} />}
            </Field>
          )}
        />
        {/* AVAILABILITY OPTIONS */}
        <Controller
          name="availability"
          control={form.control}
          render={({ field, fieldState }) => (
            <FieldSet className="gap-3">
              <FieldLegend variant="label">Availability *</FieldLegend>
              <FieldDescription>
                How many hours per week are you available to volunteer?
              </FieldDescription>
              <RadioGroup
                name={field.name}
                value={field.value}
                onValueChange={field.onChange}
                className="gap-3"
              >
                {availability_options.map((option) => (
                  <Field
                    key={option.id}
                    orientation="horizontal"
                    data-invalid={fieldState.invalid}
                  >
                    <RadioGroupItem id={option.id} value={option.label} />
                    <FieldLabel htmlFor={option.id} className="font-normal">
                      {option.label}
                    </FieldLabel>
                  </Field>
                ))}
              </RadioGroup>
              {fieldState.invalid && <FieldError errors={[fieldState.error]} />}
            </FieldSet>
          )}
        />
        {/* VOLUNTEERING OPTIONS */}
        <Controller
          name="volunteering"
          control={form.control}
          render={({ field, fieldState }) => (
            <FieldSet className="gap-3">
              <FieldLegend variant="label">Volunteering *</FieldLegend>
              <FieldDescription>
                Which of the following are you interested in volunteering?
              </FieldDescription>
              <FieldGroup data-slot="checkbox-group">
                {volunteering_options.map((option) => (
                  <Field
                    key={option.id}
                    orientation="horizontal"
                    data-invalid={fieldState.invalid}
                  >
                    <Checkbox
                      id={option.id}
                      name={field.name}
                      aria-invalid={fieldState.invalid}
                      checked={field.value.includes(option.id)}
                      onCheckedChange={(checked) => {
                        const newValue = checked
                          ? [...field.value, option.id]
                          : field.value.filter(
                              (value: any) => value !== option.id,
                            );
                        field.onChange(newValue);
                      }}
                    />
                    <FieldLabel htmlFor={option.id} className="font-normal">
                      {option.label}
                    </FieldLabel>
                  </Field>
                ))}
              </FieldGroup>
              {fieldState.invalid && <FieldError errors={[fieldState.error]} />}
            </FieldSet>
          )}
        />
        {/* PRIVACY POLICY */}
        <Controller
          name="privacy_policy"
          control={form.control}
          render={({ field, fieldState }) => (
            <Field data-invalid={fieldState.invalid}>
              <div className="flex w-fit flex-row items-center gap-3">
                <FieldLabel htmlFor={field.name}>
                  I agree to the privacy policy *
                </FieldLabel>
                <Checkbox
                  id={field.name}
                  name={field.name}
                  aria-invalid={fieldState.invalid}
                  checked={field.value}
                  onCheckedChange={field.onChange}
                />
              </div>
              {fieldState.invalid && <FieldError errors={[fieldState.error]} />}
            </Field>
          )}
        />
        <Button type="submit">Submit</Button>
      </form>
    </div>
  );
}
